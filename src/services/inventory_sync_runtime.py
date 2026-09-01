# 承担 InventorySyncService 的后台捕获、稳定化与持久化运行循环。
"""Runtime loop extracted from the public inventory sync service."""

from __future__ import annotations

import time
from collections.abc import Mapping
from datetime import datetime, timezone
from typing import Any

from src.observability import log_event
from src.services.account_settings_service import AccountSettingsService
from src.services.raw_capture_retention import prune_raw_capture_files
from src.utils.logger import logger

from .inventory_sync_contracts import InventoryCoreClient
from .inventory_sync_logging import (
    inventory_payload_log_fields,
    stored_snapshot_log_fields,
)
from .inventory_snapshot_stabilizer import InventorySnapshotStabilizer


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds")

def run_inventory_sync(service: Any) -> None:
    client: InventoryCoreClient | None = None
    fatal_error: Exception | None = None
    try:
        with service._open_dao() as dao:
            settings = AccountSettingsService(service.database_path).load("sync")
            settle_seconds = (
                service._settle_seconds
                if service._settle_seconds is not None
                else float(settings["inventory_settle_seconds"])
            )
            stabilizer = InventorySnapshotStabilizer(settle_seconds)
            current_id = dao.current_inventory_snapshot_id()
            current_has_character_instances = (
                dao.snapshot_has_independent_character_instances(current_id)
                if current_id is not None
                else False
            )
            if current_id is not None:
                previous = dao.raw_snapshot(current_id)
                if previous:
                    try:
                        stabilizer.seed_committed(previous)
                    except ValueError:
                        pass

            client = service._client_factory()
            service._client = client
            client.start()
            client.add_event_handler("event.inventory.snapshot", service._on_inventory_event)
            log_event(
                "INFO",
                "inventory_sync.core_connected",
                "Inventory sync is connected to nte-core",
                service._operation_context,
                protocol_version=service._protocol_version(client),
                capabilities=list((client.hello_result or {}).get("capabilities") or ()),
            )
            capture_device = service._capture_device_id
            if capture_device is None:
                capture_device = settings.get("capture_device_id")
            raw_enabled = service._raw_capture_enabled
            if raw_enabled is None:
                raw_enabled = bool(settings.get("raw_capture_enabled"))
            if raw_enabled and service._raw_capture_directory is not None:
                service._raw_capture_directory.mkdir(parents=True, exist_ok=True)
                service._prune_raw_captures()
                log_event(
                    "DEBUG",
                    "inventory_sync.raw_capture_enabled",
                    "Enabled nte-core raw capture diagnostics",
                    service._operation_context,
                    directory=service._raw_capture_directory,
                )
            client.start_capture(
                profile="inventory",
                device_name=capture_device,
                raw_capture="enabled" if raw_enabled else "disabled",
            )
            log_event(
                "INFO",
                "inventory_sync.capture_started",
                "Inventory sync capture started; waiting for a full inventory snapshot.",
                service._operation_context,
                raw_capture=bool(raw_enabled),
                capture_device_configured=bool(capture_device),
            )
            current_summary = dao.current_inventory_summary()
            if current_summary is not None and current_id is not None:
                log_event(
                    "INFO",
                    "inventory_sync.current_snapshot_loaded",
                    "Loaded the current stable inventory summary.",
                    service._operation_context.with_values(snapshot_id=current_id),
                    **stored_snapshot_log_fields(
                        current_summary,
                        character_instances_independent=current_has_character_instances,
                    ),
                )
            service._publish(
                "waiting" if current_summary is None else "listening",
                "Waiting to enter the game and receive the full inventory"
                if current_summary is None
                else (
                    "当前为旧版背包快照，未包含独立角色实例；"
                    "正在等待新 nte-core 写入完整角色快照"
                    if not current_has_character_instances
                    else "Inventory synced; watching for changes in the background."
                ),
                running=True,
                capturing=True,
                last_snapshot_id=current_id,
                last_item_count=(
                    int(current_summary["stored_item_count"])
                    if current_summary is not None
                    else None
                ),
            )

            retry_save_at = 0.0
            guard_generation, _guard_uids = service._full_inventory_guard()
            while not service._stop_requested.is_set():
                service._event_ready.wait(service._poll_seconds)
                event = service._take_latest_event()
                if event is not None:
                    for source_snapshot_id, items, observed_at, sequence in (
                        service._take_pending_runtime_state_deltas()
                    ):
                        updated_count = dao.apply_inventory_runtime_state_delta(
                            source_snapshot_id,
                            items,
                            observed_at_unix_ms=observed_at,
                            sequence=sequence,
                        )
                        if updated_count:
                            log_event(
                                "DEBUG",
                                "inventory_sync.runtime_state_delta_applied",
                                "Merged the partial equipment state without changing the full inventory snapshot.",
                                service._operation_context,
                                updated_count=updated_count,
                            )
                    current_guard_generation, required_uids = service._full_inventory_guard()
                    if current_guard_generation != guard_generation:
                        # A candidate collected before the apply guard must
                        # not settle after the guard is installed (or removed).
                        stabilizer.discard_pending()
                        guard_generation = current_guard_generation
                    # Some transitions from the old capture stream emit a
                    # legacy inventory event immediately after the new
                    # v0.3.5 event.  If the saved snapshot is legacy and a
                    # candidate already has independent character UIDs,
                    # allowing that fallback through would erase the
                    # candidate as a mere "revert" before it can settle.
                    # Only prefer the richer event during this one-time
                    # format upgrade; normal inventory changes remain
                    # governed by the stabilizer.
                    if (
                        not current_has_character_instances
                        and not service._event_has_independent_character_instances(event)
                        and stabilizer.pending_has_independent_character_instances
                    ):
                        log_event(
                            "DEBUG",
                            "inventory_sync.legacy_event_ignored",
                            "Ignore the old-format inventory event that follows a character-instance snapshot.",
                            service._operation_context,
                        )
                        continue
                    result = stabilizer.offer(event, required_uids=required_uids)
                    if result.status in {"collecting", "changed"}:
                        candidate_fields = inventory_payload_log_fields(event)
                        log_event(
                            "DEBUG",
                            "inventory_sync.candidate_received",
                            "Received the inventory snapshot candidate; waiting for it to stabilize.",
                            service._operation_context,
                            added_count=result.added_count,
                            removed_count=result.removed_count,
                            candidate_status=result.status,
                            **candidate_fields,
                        )
                        service._publish(
                            "collecting",
                            f"已接收 {result.item_count} 件，等待背包内容稳定",
                            running=True,
                            capturing=True,
                            pending_item_count=result.item_count,
                            added_count=result.added_count,
                            removed_count=result.removed_count,
                            error=None,
                        )
                    elif result.status == "reverted":
                        log_event(
                            "DEBUG",
                            "inventory_sync.candidate_reverted",
                            "Received an unchanged inventory snapshot; keeping the background check running.",
                            service._operation_context,
                        )
                        service._publish(
                            "listening",
                            (
                                "Received inventory content identical to the old snapshot; it does not include independent character instances, so quick assembly remains unavailable. Confirm this run uses the new nte-core, and wait for it to output a complete snapshot with characters."
                                if not current_has_character_instances
                                else "Inventory change reverted; watching for changes in the background."
                            ),
                            running=True,
                            capturing=True,
                            pending_item_count=None,
                            added_count=0,
                            removed_count=0,
                        )

                now = time.monotonic()
                stable = stabilizer.ready(now=now)
                if stable is None or now < retry_save_at:
                    continue
                service._publish(
                    "saving",
                    f"背包已稳定，正在保存 {stable.item_count} 件",
                    running=True,
                    capturing=True,
                    pending_item_count=stable.item_count,
                )
                try:
                    snapshot_id = dao.import_inventory_snapshot(
                        stable.message,
                        source="nte_core",
                        protocol_version=service._protocol_version(client),
                    )
                except Exception as exc:
                    log_event(
                        "WARNING",
                        "inventory_sync.snapshot_commit_retry",
                        "Couldn't save the backup inventory; it'll retry automatically.",
                        service._operation_context,
                        error=exc,
                        retry_delay_seconds=2,
                    )
                    retry_save_at = time.monotonic() + 2.0
                    service._publish(
                        "error",
                        "Failed to save the stable inventory snapshot; the background will retry automatically.",
                        running=True,
                        capturing=True,
                        error=f"{type(exc).__name__}: {exc}",
                        error_code="SNAPSHOT_SAVE_FAILED",
                    )
                    continue
                stabilizer.mark_committed(stable.fingerprint)
                current_has_character_instances = dao.snapshot_has_independent_character_instances(snapshot_id)
                committed_summary = dao.inventory_snapshot_summary(snapshot_id) or {}
                committed_context = service._operation_context.with_values(
                    snapshot_id=snapshot_id,
                )
                log_event(
                    "INFO",
                    "inventory_sync.snapshot_committed",
                    "Stable inventory snapshot saved.",
                    committed_context,
                    protocol_version=service._protocol_version(client),
                    **stored_snapshot_log_fields(
                        committed_summary,
                        character_instances_independent=current_has_character_instances,
                    ),
                )
                if service._template_refresh is not None:
                    try:
                        refreshed = service._template_refresh()
                        if isinstance(refreshed, Mapping) and refreshed.get("changed"):
                            log_event(
                                "INFO",
                                "inventory_sync.templates_refreshed",
                                "Public character and halo templates refreshed.",
                                committed_context,
                                role_count=int(refreshed.get("role_count", 0)),
                                fork_count=int(refreshed.get("fork_count", 0)),
                            )
                    except Exception as exc:
                        # 背包快照已经成功提交，模板缓存刷新不能阻断同步监听。
                        log_event(
                            "WARNING",
                            "inventory_sync.template_refresh_failed",
                            "Public character and Arc Disk template refresh failed; will retry on the next sync.",
                            committed_context,
                            error=exc,
                        )
                try:
                    retention = dao.prune_inventory_snapshots()
                    if retention["deleted_snapshot_count"]:
                        log_event(
                            "INFO",
                            "inventory_sync.retention_applied",
                            "Cleared historical inventory snapshots per the retention policy.",
                            committed_context,
                            deleted_snapshot_count=retention["deleted_snapshot_count"],
                            retained_snapshot_count=retention["total_after"],
                        )
                except Exception as exc:
                    # 新快照已经安全提交，清理失败不能让同步服务重新导入同一份数据。
                    log_event(
                        "WARNING",
                        "inventory_sync.retention_failed",
                        "History inventory-snapshot cleanup failed; will retry on the next sync or manual maintenance.",
                        committed_context,
                        error=exc,
                    )
                retry_save_at = 0.0
                service._publish(
                    "listening",
                    "Inventory sync done; watching for changes in the background.",
                    running=True,
                    capturing=True,
                    pending_item_count=None,
                    added_count=0,
                    removed_count=0,
                    last_snapshot_id=snapshot_id,
                    last_item_count=stable.item_count,
                    last_synced_at_utc=_utc_now(),
                    error=None,
                    error_code=None,
                )
    except Exception as exc:
        fatal_error = exc
        log_event(
            "ERROR",
            "inventory_sync.failed",
            "Inventory sync service stopped abnormally.",
            service._operation_context,
            error=exc,
            error_code=(
                str(getattr(exc, "domain_code"))
                if getattr(exc, "domain_code", None)
                else type(exc).__name__
            ),
        )
        service._publish(
            "error",
            "Inventory sync service stopped",
            running=False,
            capturing=False,
            error=f"{type(exc).__name__}: {exc}",
            error_code=(
                str(getattr(exc, "domain_code"))
                if getattr(exc, "domain_code", None)
                else type(exc).__name__
            ),
        )
    finally:
        if client is not None:
            try:
                client.remove_event_handler("event.inventory.snapshot", service._on_inventory_event)
            except Exception:
                pass
            try:
                client.stop_capture()
            except Exception:
                pass
            service._prune_raw_captures()
            try:
                client.close()
            except Exception:
                pass
        service._client = None
        if fatal_error is None:
            log_event(
                "INFO",
                "inventory_sync.stopped",
                "Inventory sync stopped",
                service._operation_context,
            )
            service._publish(
                "stopped",
                "Inventory sync stopped",
                running=False,
                capturing=False,
                pending_item_count=None,
            )


def prune_raw_captures(service: Any) -> None:
    """Best-effort cleanup; packet capture must never fail because pruning did."""
    if service._raw_capture_directory is None:
        return
    try:
        result = prune_raw_capture_files(service._raw_capture_directory)
    except Exception as exc:
        logger.warning(f"清理 nte-core .pcapng 诊断文件失败：{exc}")
        return
    if result.deleted_count:
        logger.info(
            "已自动清理 {} 个旧 .pcapng 诊断文件，释放 {:.1f} MiB；"
            "当前保留 {} 个",
            result.deleted_count,
            result.deleted_bytes / (1024 * 1024),
            result.retained_count,
        )
