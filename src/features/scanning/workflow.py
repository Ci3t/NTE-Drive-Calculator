# 编排扫描、解析、文件生命周期与进度回调。
"""Scanning workflow implementation used by ScanningController."""

from __future__ import annotations

from PySide6.QtWidgets import QApplication, QMessageBox, QProgressDialog

from src.app.constants import DRONE_HELP, OFFLINE_HELP, SCAN_HELP
from src.app.dialogs import show_help
from src.app.theme import current_style_sheet
from src.app.workers import FullVisualScanParseWorkerThread, ScanWorkerThread
from src.features.allocation.execute_page import build_execute_page
from src.features.allocation.preference_modes import role_preference_mode_error
from src.features.allocation.role_selector import RoleSelector
from src.features.scanning.dependencies import (
    current_scanning_dependencies as _current_scanning_dependencies,
    scanning_dependencies_are_current as _scanning_dependencies_are_current,
    task_scanning_dependencies as _task_scanning_dependencies,
)
from src.features.scanning.manual_recovery import complete_pending_manual_items
from src.features.scanning.operation_logging import (
    begin_scan_operation as _begin_scan_operation,
    scan_event as _scan_event,
)
from src.features.scanning.post_action_dialog import load_scan_post_action_config, show_scan_post_action_dialog
from src.features.scanning.scan_contracts import (
    offline_scope_replaces_inventory,
    vision_cancel_message,
)
from src.features.scanning.post_action_summary import append_state_mismatch_summary
from src.domain.post_actions import post_actions_enabled, validate_post_action_config
from src.features.scanning.vision_worker import VisionWorkerThread
from src.services.full_visual_snapshot_commit import IncompleteVisionScanError, commit_completed_vision_inventory
from src.utils.logger import logger

def _page_execute(self):
    return build_execute_page(
        self,
        lambda: RoleSelector(
            priority_config_path_provider=lambda: (
                _current_scanning_dependencies(self).user_config_dir / "priority_config.json"
            ),
            style_sheet=current_style_sheet(),
            help_callback=show_help,
        ),
        SCAN_HELP,
        DRONE_HELP,
        OFFLINE_HELP,
        show_help,
    )


def _on_scan_change(self, id):
    if hasattr(self, "offline_frame"):
        self.offline_frame.setVisible(id == 3)
    self.total_count_frame.setVisible(id == 1)
    if hasattr(self, "full_scan_driver_frame"):
        self.full_scan_driver_frame.setVisible(id == 1)
    if hasattr(self, "scan_dual_thread_frame"):
        self.scan_dual_thread_frame.setVisible(id == 1)
    self.drone_frame.setVisible(id == 2)


def _on_priority_changed(self):
    pass


def _open_scan_post_action_manager(self):
    dependencies = _current_scanning_dependencies(self)
    show_scan_post_action_dialog(
        self.dialog_parent,
        dependencies.user_config_dir,
        dependencies.config_dir,
        user_database_path=dependencies.user_database_path,
    )


def _do_exec(self):
    dependencies = _current_scanning_dependencies(self)
    sel = self.role_selector.get_selected()
    sm = str(self.scan_group.checkedId())
    parse_only = not sel and sm in ("1", "2", "3")
    if not sel and not parse_only:
        QMessageBox.warning(self.dialog_parent, "Tip", "Please select a target character first!")
        return
    total_drives = None
    capture_driver = "mouse"
    if sm == "1":
        driver_button = (
            self.full_scan_driver_group.checkedButton()
            if hasattr(self, "full_scan_driver_group")
            else None
        )
        if driver_button is not None:
            capture_driver = str(driver_button.property("capture_driver") or "mouse")
        raw_count = self.total_count_edit.text().strip()
        if not raw_count:
            QMessageBox.warning(
                self.dialog_parent,
                "Tip",
                "Please fill in the inventory count before the full scan.",
            )
            return
        total_drives = int(raw_count)
        if not 0 < total_drives <= 2000:
            QMessageBox.warning(
                self.dialog_parent,
                "Tip",
                "Inventory count must be between 1 and 2000.",
            )
            return
    if parse_only:
        QMessageBox.information(
            self.dialog_parent,
            "Generate inventory data only",
            "No character is selected; this scan parse will only write the SQLite inventory snapshot, not run a loadout calculation.",
        )
    offline_scope = None
    if sm == "3":
        checked = self.offline_group.checkedButton() if hasattr(self, "offline_group") else None
        offline_scope = checked.property("offline_key") if checked else "incremental"
        if offline_scope == "all":
            ret = QMessageBox.warning(
                self.dialog_parent,
                "All-screenshot parse",
                "A full-scan parse reads every screenshot in the folder root, which may re-write old screenshots into inventory.\n\nIf inventory becomes abnormal, re-run a full scan.\n\nAre you sure you want to continue?",
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.No,
            )
            if ret != QMessageBox.Yes:
                return
    pending_drone_mode = None
    if sm == "2":
        pending_drone_mode = "auto" if self.drone_group.checkedId() == 1 else "semi"
        if pending_drone_mode == "auto" and not (dependencies.screenshot_dir / "raw_drive_0001.png").exists():
            QMessageBox.warning(
                self.dialog_parent,
                "A full rescan is needed",
                "The parse logic changed with the version update; a full rescan is needed",
            )
            return
    strat = ["role_priority", "global_optimal", "update_mode"][max(0, min(2, self.strategy_group.checkedId()))]
    cs = self.role_selector.get_custom_sets()
    cw = self.role_selector.get_custom_weapons() if hasattr(self.role_selector, "get_custom_weapons") else {}
    tmf = self.role_selector.get_tape_main_filters()
    cpm = self.role_selector.get_crit_priority_modes()
    crc = self.role_selector.get_crit_rate_caps()
    if strat == "global_optimal":
        # Global solving has no per-role preference contract.  Keep it usable
        # with the new defaults, and only send user-authored overrides so the
        # existing validation can explain unsupported combinations.
        tmf = self.role_selector.get_tape_main_filter_overrides()
        cpm = self.role_selector.get_crit_priority_mode_overrides()
        crc = self.role_selector.get_crit_rate_cap_overrides()
    sem = self.role_selector.get_set_effect_modes()
    pg = self.role_selector.get_priority_groups() if hasattr(self.role_selector, "get_priority_groups") else None
    preference_error = role_preference_mode_error(strat, tmf, cpm, crc)
    if preference_error:
        QMessageBox.warning(
            self.dialog_parent,
            "Stat self-selection unavailable",
            preference_error,
        )
        return
    if not parse_only and not self._allocation_filter_settings_are_valid():
        return
    if not parse_only and not self._confirm_unsaved_allocation_before_recompute():
        return
    post_actions_config = None
    if sm == "1":
        post_actions_config = load_scan_post_action_config(
            dependencies.user_config_dir,
            user_database_path=dependencies.user_database_path,
        )
        post_action_error = validate_post_action_config(post_actions_config)
        if post_action_error:
            QMessageBox.warning(
                self.dialog_parent,
                "Invalid post-scan management config",
                post_action_error,
            )
            return
    self.btn_run.setEnabled(False)
    self.btn_run.setText("\u23f3 Calculating...")
    self.result_card.setVisible(False)
    self._pending_strat = strat
    self._pending_sel = sel
    self._pending_cs = cs
    self._pending_custom_weapons = cw
    self._pending_tape_main_filters = tmf
    self._pending_crit_priority_modes = cpm
    self._pending_crit_rate_caps = crc
    self._pending_set_effect_modes = sem
    self._pending_priority_groups = pg
    self._pending_filter_settings = self._allocation_filter_settings
    self._pending_archive_paths = []
    self._pending_parse_only = parse_only

    if sm == "3":
        scope = {"full": "full", "incremental": "incremental", "all": "all"}.get(offline_scope, "incremental")
        self._start_vision_processing(replace_output=offline_scope_replaces_inventory(scope), parse_scope=scope)
    elif sm == "2":
        drone_mode = pending_drone_mode or ("auto" if self.drone_group.checkedId() == 1 else "semi")
        self._start_scan(drone_mode)
    elif sm == "1":
        parse_during_scan = True
        if hasattr(self, "scan_dual_thread_check"):
            parse_during_scan = bool(self.scan_dual_thread_check.isChecked())
        amd_compatibility = False
        if hasattr(self, "scan_amd_compat_check"):
            amd_compatibility = bool(self.scan_amd_compat_check.isChecked())
        if amd_compatibility:
            parse_during_scan = False
        self._start_gamepad_scan(
            total_drives,
            post_actions_config=post_actions_config,
            selected_roles=None,
            parse_during_scan=parse_during_scan,
            amd_compatibility=amd_compatibility,
            capture_driver=capture_driver,
        )
    else:
        self._allocation_controller.start(
            strategy=strat,
            selected_roles=sel,
            custom_sets=cs,
            tape_main_filters=tmf,
            crit_priority_modes=cpm,
            set_effect_modes=sem,
            priority_groups=pg,
            crit_rate_caps=crc,
            custom_weapons=cw,
            filter_settings=self._allocation_filter_settings,
        )


def _start_vision_processing(self, replace_output=False, parse_scope="all"):
    dependencies = _current_scanning_dependencies(self)
    self._scan_dependencies = dependencies
    if not getattr(self, "_scan_operation_active", False):
        _begin_scan_operation(
            self,
            dependencies,
            route="offline_parse",
            parse_scope=parse_scope,
        )
    input_dir = str(dependencies.screenshot_dir)
    self._pending_archive_paths = []
    self._pending_parse_scope = parse_scope
    skip_names = self._prepare_incremental_parse(parse_scope)
    if skip_names is None:
        self.btn_run.setEnabled(True)
        self.btn_run.setText("\u26a1  Calculate")
        self._pending_parse_only = False
        return
    matching_files = self._matching_scope_files(parse_scope, skip_names)
    if not matching_files:
        deleted = self._delete_paths(getattr(self, "_pending_delete_after_parse", []) or [])
        self._pending_delete_after_parse = []
        self.btn_run.setEnabled(True)
        self.btn_run.setText("\u26a1  Calculate")
        self._pending_parse_only = False
        self._update_inventory_status()
        _scan_event(
            self,
            "INFO",
            "scanning.succeeded",
            "Scan parse complete",
            success_count=0,
            failed_count=0,
            duplicate_count=deleted,
            snapshot_written=False,
        )
        QMessageBox.information(
            self.dialog_parent,
            "Parse complete",
            f"解析成功 0 张，解析失败 0 张，过滤重复 {deleted} 张。",
        )
        return
    self._vision_worker = VisionWorkerThread(
        input_dir,
        self,
        replace_output=replace_output,
        parse_scope=parse_scope,
        skip_names=skip_names,
        config_dir=str(dependencies.config_dir),
    )
    self._progress_dlg = QProgressDialog(
        "Parsing screenshots\u2026",
        "Cancel",
        0,
        100,
        self.dialog_parent,
    )
    self._progress_dlg.setWindowTitle("Screenshot parsing progress")
    self._progress_dlg.setMinimumWidth(400)
    self._progress_dlg.setAutoClose(False)
    self._progress_dlg.setAutoReset(False)
    self._progress_dlg.canceled.connect(self._on_vision_cancel)
    self._progress_dlg.show()
    self._vision_worker.progress.connect(self._on_vision_progress)
    self._vision_worker.processing_done.connect(self._on_vision_done)
    self._vision_worker.canceled.connect(self._on_vision_canceled)
    self._vision_worker.error.connect(self._on_vision_error)
    self._vision_worker.start()


def _on_vision_progress(self, current, total, filename):
    self._progress_dlg.setMaximum(total)
    self._progress_dlg.setValue(current)
    self._progress_dlg.setLabelText(f"正在解析 ({current}/{total}): {filename}")


def _on_vision_done(self, stats):
    dependencies = _task_scanning_dependencies(self)
    stats = stats or {}
    if not _scanning_dependencies_are_current(self, dependencies):
        self.btn_run.setEnabled(True)
        self.btn_run.setText("\u26a1  Calculate")
        self._pending_parse_only = False
        return
    self._pending_archive_paths = []
    logger.info("Vision parse thread finished; about to start the allocation computation...")
    if hasattr(self, "_progress_dlg") and self._progress_dlg:
        self._progress_dlg.close()
    vision_worker = getattr(self, "_vision_worker", None)
    if vision_worker is not None and vision_worker.isRunning():
        vision_worker.wait(5000)
    post = self._postprocess_vision_files(stats)
    manual_items = []
    pending_manual_count = int(stats.get("pending_manual_count", 0) or 0)
    if pending_manual_count:
        try:
            manual_result = complete_pending_manual_items(
                self.dialog_parent,
                stats,
                dependencies.config_dir,
            )
            if manual_result is None:
                _scan_event(
                    self,
                    "WARNING",
                    "scanning.cancelled",
                    "User cancelled scan re-entry",
                    pending_manual_count=pending_manual_count,
                )
                QMessageBox.information(
                    self.dialog_parent,
                    "Re-entry cancelled",
                    "This full vision scan did not write a SQLite inventory snapshot.",
                )
                return
            manual_items = manual_result
        except Exception as exc:
            logger.error(f"补录待识别装备失败: {exc}")
            _scan_event(
                self,
                "ERROR",
                "scanning.failed",
                "Scan re-entry failed",
                stage="manual_recovery",
                error=exc,
            )
            QMessageBox.warning(
                self.dialog_parent,
                "Re-entry failed",
                f"本次扫描未写入 SQLite 背包快照：{exc}",
            )
            return
    success_count = int(stats.get("success_count", 0) or 0)
    failed_count = int(stats.get("failed_count", 0) or 0)
    duplicate_count = int(stats.get("duplicate_count", 0) or 0) + int(post.get("probe_duplicates", 0) or 0)
    summary = f"解析成功 {success_count} 张，解析失败 {failed_count} 张，过滤重复 {duplicate_count} 张。"
    vision_snapshot_id = None
    try:
        vision_snapshot_id = commit_completed_vision_inventory(
            dependencies.user_database_path,
            stats,
            manual_items,
        )
    except IncompleteVisionScanError as exc:
        _scan_event(
            self,
            "WARNING",
            "scanning.incomplete",
            "Full vision-scan parse is incomplete",
            expected_count=exc.expected_count,
            parsed_count=exc.parsed_count,
            failed_count=exc.failed_count,
        )
        self.btn_run.setEnabled(True)
        self.btn_run.setText("\u26a1  Calculate")
        self._pending_parse_only = False
        QMessageBox.warning(
            self.dialog_parent,
            "Scan result is incomplete",
            f"{exc}\n本次结果未切换 SQLite 当前库存快照。",
        )
        return
    except Exception as exc:
        logger.error(f"视觉扫描 SQLite 快照写入失败: {exc}")
        _scan_event(
            self,
            "ERROR",
            "scanning.failed",
            "Vision inventory snapshot write failed",
            stage="snapshot_commit",
            error=exc,
        )
        QMessageBox.warning(
            self.dialog_parent,
            "Inventory write failed",
            f"本次扫描未写入 SQLite 背包快照：{exc}",
        )
        return
    if isinstance(vision_snapshot_id, int) and vision_snapshot_id > 0:
        summary += f"\n已写入视觉扫描库存快照 #{vision_snapshot_id}；没有抓包快照时可用于计算和自动装配。"
        refresh_home = getattr(self, "_refresh_home", None)
        if callable(refresh_home):
            refresh_home()
    if pending_manual_count:
        summary += (
            f"\n待补录 {pending_manual_count} 件，已补录 {len(manual_items)} 件并与本次识别结果共同写入 SQLite 快照。"
        )
    _scan_event(
        self,
        "INFO",
        "scanning.succeeded",
        "Scan parse complete",
        parse_scope=stats.get("parse_scope"),
        success_count=success_count,
        failed_count=failed_count,
        duplicate_count=duplicate_count,
        pending_manual_count=pending_manual_count,
        recovered_manual_count=len(manual_items),
        snapshot_id=vision_snapshot_id,
        snapshot_written=bool(vision_snapshot_id),
    )
    if stats.get("post_actions_enabled"):
        summary += (
            "\n扫描后管理："
            f"参与计算 {int(stats.get('post_action_candidate_count', 0) or 0)} 件，"
            f"目标变更 {int(stats.get('post_action_target_count', 0) or 0)} 个，"
            f"已处理 {int(stats.get('post_action_applied_count', 0) or 0)} 个。"
            f"\n弃置 {int(stats.get('discard_set_count', 0) or 0)} 个，"
            f"取消弃置 {int(stats.get('discard_clear_count', 0) or 0)} 个；"
            f"锁定 {int(stats.get('lock_set_count', 0) or 0)} 个，"
            f"取消锁定 {int(stats.get('lock_clear_count', 0) or 0)} 个。"
        )
        filtered_parts = []
        if int(stats.get("post_action_quality_filtered_count", 0) or 0):
            filtered_parts.append(f"品质范围过滤 {int(stats.get('post_action_quality_filtered_count', 0) or 0)} 件")
        if int(stats.get("post_action_type_filtered_count", 0) or 0):
            filtered_parts.append(f"处理类别过滤 {int(stats.get('post_action_type_filtered_count', 0) or 0)} 件")
        if int(stats.get("post_action_type_range_filtered_count", 0) or 0):
            filtered_parts.append(f"类型范围过滤 {int(stats.get('post_action_type_range_filtered_count', 0) or 0)} 件")
        if filtered_parts:
            summary += "\n" + "，".join(filtered_parts) + "。"
        summary = append_state_mismatch_summary(summary, stats)
    details = []
    if post.get("moved_failed"):
        details.append(f"失败截图已移动到 failed 文件夹 {post['moved_failed']} 张。")
    if post.get("renamed"):
        details.append(f"增量截图已改名接入全量序列 {post['renamed']} 张。")
    if details:
        summary += "\n" + "\n".join(details)
    if getattr(self, "_pending_parse_only", False):
        self._pending_archive_paths = []
        self.btn_run.setEnabled(True)
        self.btn_run.setText("\u26a1  Calculate")
        self._update_inventory_status()
        QMessageBox.information(
            self.dialog_parent,
            "Inventory data generated",
            summary + "\n\nNo character priority was configured, so only the SQLite inventory snapshot was generated/updated; no loadout calculation was done.",
        )
        self._pending_parse_only = False
        return
    from PySide6.QtCore import QTimer

    QMessageBox.information(self.dialog_parent, "Screenshot parse complete", summary)
    QTimer.singleShot(100, self._start_allocation_worker)


def _on_vision_error(self, err):
    _scan_event(
        self,
        "ERROR",
        "scanning.failed",
        "Screenshot parse failed",
        stage="vision_parse",
        error=err,
    )
    self._progress_dlg.close()
    self.btn_run.setEnabled(True)
    self.btn_run.setText("\u26a1  Calculate")
    self._pending_parse_only = False
    QMessageBox.critical(
        self.dialog_parent,
        "Parse failed",
        f"截图解析出错:\n{err}",
    )


def _on_vision_cancel(self):
    vision_worker = getattr(self, "_vision_worker", None)
    if vision_worker is not None and vision_worker.isRunning():
        vision_worker.request_cancel()
        self._progress_dlg.setCancelButton(None)
        self._progress_dlg.setLabelText("Cancelling parse; waiting for the current screenshot to finish...")
        return
    self.btn_run.setEnabled(True)
    self.btn_run.setText("\u26a1  Calculate")


def _on_vision_canceled(self, count):
    _scan_event(
        self,
        "WARNING",
        "scanning.cancelled",
        "User cancelled the screenshot parse",
        parsed_count=int(count or 0),
    )
    if hasattr(self, "_progress_dlg") and self._progress_dlg:
        self._progress_dlg.close()
    self.btn_run.setEnabled(True)
    self.btn_run.setText("Start calculation")
    self._pending_parse_only = False
    QMessageBox.information(
        self.dialog_parent,
        "Parse cancelled",
        vision_cancel_message(count),
    )


def _start_scan(self, drone_mode):
    dependencies = _current_scanning_dependencies(self)
    self._scan_dependencies = dependencies
    _begin_scan_operation(self, dependencies, route=str(drone_mode))
    self._pending_scan_mode = drone_mode
    self.showMinimized()
    self._scan_worker = ScanWorkerThread(
        output_dir=dependencies.screenshot_dir,
        template_path=dependencies.template_dir / "new_tag.png",
        mode=drone_mode,
        parent=self,
    )
    self._scan_worker.scan_done.connect(self._on_scan_done)
    self._scan_worker.error.connect(self._on_scan_error)
    self._start_scan_hotkeys(drone_mode)
    self.btn_run.setText(f"⏳  扫描中... ({self._hotkey_manager.configuration.stop} 停止)")
    self._scan_worker.start()


def _start_gamepad_scan(
    self, total_drives, post_actions_config=None, selected_roles=None, parse_during_scan=True,
    amd_compatibility=False, capture_driver="mouse",
):
    dependencies = _current_scanning_dependencies(self)
    self._scan_dependencies = dependencies
    self._replace_inventory_on_next_parse = True
    capture_driver = "gamepad" if capture_driver == "gamepad" else "mouse"
    self._pending_scan_mode = capture_driver
    self._pending_parse_scope = "full"
    self._pending_delete_after_parse = []
    self._pending_probe_duplicate_count = 0
    self._gamepad_parse_progress = (0, total_drives, "")
    self._gamepad_pipeline_finished = False
    self._gamepad_post_actions_enabled = bool(post_actions_enabled(post_actions_config))
    self._gamepad_suppress_parse_ui = False
    action_hint = ""
    if self._gamepad_post_actions_enabled:
        action_hint = (
            "\n\nPost-scan management is on: after parsing, discard/lock states are still calculated and synced. Do not change sorting, filtering, scrolling, or manually manipulate the inventory after the scan starts."
        )
    ret = QMessageBox.question(
        self.dialog_parent,
        "Full-scan preparation",
        "After you click \u201cOK\u201d, the program will minimize and get ready to start a full scan.\n\nSwitch to the game's drive warehouse page.\n"
        + (
            "Scroll the list to the top; after the countdown the app clicks with random grid offsets and scrolls through the screenshots."
            if capture_driver == "mouse"
            else "Make sure the first drive in the first row is selected; after the countdown the app takes over the virtual gamepad to page through."
        )
        + action_hint,
        QMessageBox.Ok | QMessageBox.Cancel,
        QMessageBox.Cancel,
    )
    if ret != QMessageBox.Ok:
        self.btn_run.setEnabled(True)
        self.btn_run.setText("\u26a1  Calculate")
        self._replace_inventory_on_next_parse = False
        self._pending_scan_mode = None
        self._gamepad_post_actions_enabled = False
        self._gamepad_suppress_parse_ui = False
        return
    _begin_scan_operation(
        self,
        dependencies,
        route=capture_driver,
        expected_capture_count=int(total_drives or 0),
        parse_during_scan=bool(parse_during_scan),
        post_actions_enabled=bool(self._gamepad_post_actions_enabled),
    )
    self.showMinimized()
    self._gamepad_worker = FullVisualScanParseWorkerThread(
        total_drives=total_drives,
        screenshot_dir=dependencies.screenshot_dir,
        config_dir=dependencies.config_dir,
        user_database_path=dependencies.user_database_path,
        parent=self,
        post_actions_config=post_actions_config,
        selected_roles=selected_roles,
        parse_during_scan=parse_during_scan,
        amd_compatibility=amd_compatibility,
        capture_driver=capture_driver,
        result_is_current=lambda: (
            self.app_context.generation == dependencies.generation
            and self.app_context.account.active_account_id == dependencies.account_id
            and self.app_context.account.user_database_path == dependencies.user_database_path
        ),
    )
    self._gamepad_worker.scan_done.connect(self._on_gamepad_scan_done)
    self._gamepad_worker.progress.connect(self._on_gamepad_parse_progress)
    self._gamepad_worker.parse_done.connect(self._on_gamepad_parse_done)
    self._gamepad_worker.post_actions_ready.connect(self._on_gamepad_post_actions_ready)
    self._gamepad_worker.processing_done.connect(self._on_gamepad_pipeline_done)
    self._gamepad_worker.error.connect(self._on_gamepad_error)
    self._start_scan_hotkeys(capture_driver)
    label = "Mouse" if capture_driver == "mouse" else "Gamepad"
    self.btn_run.setText(f"⏳  {label}扫描/解析中... ({self._hotkey_manager.configuration.stop} 停止)")
    self._gamepad_worker.start()


def _on_gamepad_scan_done(self, captured, total):
    if getattr(self, "_gamepad_pipeline_finished", False):
        return
    if getattr(self, "_gamepad_suppress_parse_ui", False):
        return
    self.showNormal()
    self.activateWindow()
    current, progress_total, filename = getattr(self, "_gamepad_parse_progress", (0, total, ""))
    progress_total = max(int(progress_total or 0), int(total or 0), int(captured or 0), 1)
    dlg = getattr(self, "_progress_dlg", None)
    if dlg and dlg.isVisible():
        self._on_gamepad_parse_progress(current, progress_total, filename)
        return
    self._progress_dlg = QProgressDialog(
        "Scan complete; parsing screenshots...",
        "",
        0,
        progress_total,
        self.dialog_parent,
    )
    self._progress_dlg.setWindowTitle("Full-parse progress")
    self._progress_dlg.setMinimumWidth(420)
    self._progress_dlg.setAutoClose(False)
    self._progress_dlg.setAutoReset(False)
    self._progress_dlg.setCancelButton(None)
    self._progress_dlg.show()
    self._on_gamepad_parse_progress(current, progress_total, filename)


def _on_gamepad_parse_progress(self, current, total, filename):
    self._gamepad_parse_progress = (current, total, filename)
    if getattr(self, "_gamepad_suppress_parse_ui", False):
        return
    dlg = getattr(self, "_progress_dlg", None)
    if not dlg:
        return
    dlg.setMaximum(max(int(total or 0), 1))
    dlg.setValue(int(current or 0))
    if filename:
        dlg.setLabelText(f"扫描完成，正在解析 ({current}/{total}): {filename}")
    else:
        dlg.setLabelText(f"扫描完成，正在等待解析进度... ({current}/{total})")


def _on_gamepad_parse_done(self):
    dlg = getattr(self, "_progress_dlg", None)
    if dlg:
        dlg.close()
        self._progress_dlg = None


def _on_gamepad_post_actions_ready(self):
    self._gamepad_suppress_parse_ui = True
    self._on_gamepad_parse_done()
    self.showMinimized()
    QApplication.processEvents()
    worker = getattr(self, "_gamepad_worker", None)
    if worker is not None and hasattr(worker, "acknowledge_post_actions_ready"):
        worker.acknowledge_post_actions_ready()


def _on_gamepad_error(self, err):
    _scan_event(
        self,
        "ERROR",
        "scanning.failed",
        "Full vision scan failed",
        stage="full_visual_pipeline",
        error=err,
    )
    self._stop_scan_hotkeys()
    self._gamepad_pipeline_finished = True
    self._gamepad_suppress_parse_ui = False
    self._gamepad_post_actions_enabled = False
    self._replace_inventory_on_next_parse = False
    self.showNormal()
    self.activateWindow()
    if hasattr(self, "_progress_dlg") and self._progress_dlg:
        self._progress_dlg.close()
    self.btn_run.setEnabled(True)
    self.btn_run.setText("\u26a1  Calculate")
    self._pending_parse_only = False
    QMessageBox.critical(
        self.dialog_parent,
        "Full vision scan failed",
        f"全量扫描出错:\n{err}",
    )


def _on_gamepad_pipeline_done(self, stats):
    self._stop_scan_hotkeys()
    self._gamepad_pipeline_finished = True
    self._gamepad_suppress_parse_ui = False
    self._gamepad_post_actions_enabled = False
    self.showNormal()
    self.activateWindow()
    self._replace_inventory_on_next_parse = False
    self._pending_scan_mode = None
    if stats.get("discarded_stale"):
        self.btn_run.setEnabled(True)
        self.btn_run.setText("\u26a1  Calculate")
        self._pending_parse_only = False
        return
    self._on_vision_done(stats)


def _on_scan_done(self, count):
    self._stop_scan_hotkeys()
    self.showNormal()
    self.activateWindow()
    if count > 0:
        replace_output = getattr(self, "_replace_inventory_on_next_parse", False)
        self._replace_inventory_on_next_parse = False
        scan_mode = getattr(self, "_pending_scan_mode", None)
        if replace_output or scan_mode == "gamepad":
            self._start_vision_processing(replace_output=True, parse_scope="full")
        elif scan_mode == "auto":
            self._start_vision_processing(replace_output=False, parse_scope="incremental_auto")
        elif scan_mode == "semi":
            self._start_vision_processing(replace_output=False, parse_scope="incremental_semi")
        else:
            self._start_vision_processing(replace_output=False, parse_scope="incremental")
    else:
        self._replace_inventory_on_next_parse = False
        self.btn_run.setEnabled(True)
        self.btn_run.setText("\u26a1  Calculate")
        self._pending_parse_only = False
        _scan_event(
            self,
            "INFO",
            "scanning.succeeded",
            "Scan complete with no new equipment captured",
            captured_count=0,
            snapshot_written=False,
        )
        QMessageBox.information(
            self.dialog_parent,
            "Scan complete",
            "No new equipment captured; nothing to parse.",
        )


def _on_scan_error(self, err):
    _scan_event(
        self,
        "ERROR",
        "scanning.failed",
        "Scan capture failed",
        stage="capture",
        error=err,
    )
    self._stop_scan_hotkeys()
    self.showNormal()
    self.activateWindow()
    self.btn_run.setEnabled(True)
    self.btn_run.setText("\u26a1  Calculate")
    self._pending_parse_only = False
    QMessageBox.critical(
        self.dialog_parent,
        "Scan failed",
        f"扫描出错:\n{err}",
    )


