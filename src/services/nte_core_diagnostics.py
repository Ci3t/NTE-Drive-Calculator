# 收集并格式化可独立查看的 nte-core 抓包诊断报告。
"""Collect a compact, actionable nte-core capture diagnostic report."""

from __future__ import annotations

import json
from collections.abc import Callable, Mapping
from pathlib import Path
from typing import Any

from src.integrations.nte_core import (
    NteCoreClient,
    NteCoreError,
    NteCoreRpcError,
    resolve_nte_core_executable,
)
from src.integrations.windows_capture_diagnostics import collect_windows_capture_support


DiagnosticResult = dict[str, Any]


def collect_nte_core_diagnostics(
    *,
    cwd: str | Path | None = None,
    client_factory: Callable[[Path], NteCoreClient] | None = None,
) -> DiagnosticResult:
    """Inspect the bundled core and Windows capture prerequisites without capture.

    ``capture.detect`` is the sole core RPC. Windows support facts are read-only and
    contain no addresses, MACs, endpoints or network-configuration changes.
    """

    result: DiagnosticResult = {"ok": False}
    client: NteCoreClient | None = None
    try:
        executable = resolve_nte_core_executable()
        client = (
            client_factory(executable)
            if client_factory is not None
            else NteCoreClient(executable=executable, cwd=cwd, timeout=10.0)
        )
        client.start()
        hello = client.hello_result or {}
        result["core"] = {
            "version": hello.get("core_version"),
            "protocol_version": hello.get("protocol_version"),
        }
        result["windows_capture_support"] = collect_windows_capture_support(
            core_executable=executable
        )
        detected = client.detect_capture_environment()
        if not isinstance(detected, Mapping):
            raise TypeError("capture.detect returned an invalid result")
        result["capture_detect"] = dict(detected)
        result["ok"] = True
    except NteCoreError as exc:
        result["error"] = str(exc)
        result["error_type"] = type(exc).__name__
        if isinstance(exc, NteCoreRpcError):
            result["domain_code"] = exc.domain_code
            result["rpc_code"] = exc.code
            result["rpc_data"] = _compact_rpc_data(exc.data)
        _copy_recent_stderr(result, client)
    except Exception as exc:
        result["error"] = str(exc)
        result["error_type"] = type(exc).__name__
        _copy_recent_stderr(result, client)
    finally:
        if client is not None:
            client.close()
    return result


def format_nte_core_diagnostics(result: Mapping[str, Any]) -> str:
    """Produce a copyable support report containing only actionable capture facts."""

    lines = ["NTE Drive Calc \u00b7 nte-core capture diagnostics"]
    core = result.get("core")
    if isinstance(core, Mapping):
        lines.append(
            "核心："
            f"v{core.get('version', '未知')}（协议 {core.get('protocol_version', '未知')}）"
        )

    detected = result.get("capture_detect")
    if not isinstance(detected, Mapping):
        lines.extend(_format_core_error(result))
        return "\n".join(lines)

    support = result.get("windows_capture_support")
    lines.extend(_format_capture_summary(detected))
    if isinstance(support, Mapping):
        lines.extend(_format_windows_support(support))
    lines.extend(_format_next_step(detected, support if isinstance(support, Mapping) else {}))
    return "\n".join(lines)


def capture_device_names(detected: Mapping[str, Any]) -> list[str]:
    """Return unique capture device names that nte-core can accept manually."""

    devices = detected.get("devices")
    if not isinstance(devices, list):
        return []

    names: list[str] = []
    seen: set[str] = set()
    for device in devices:
        name = device if isinstance(device, str) else device.get("name") if isinstance(device, Mapping) else None
        if not isinstance(name, str):
            continue
        name = name.strip()
        if name and name not in seen:
            names.append(name)
            seen.add(name)
    return names


def _copy_recent_stderr(result: DiagnosticResult, client: NteCoreClient | None) -> None:
    if client is not None and client.recent_stderr:
        result["stderr"] = list(client.recent_stderr[-3:])


def _format_capture_summary(detected: Mapping[str, Any]) -> list[str]:
    devices = capture_device_names(detected)
    lines = [
        "",
        "Capture enumeration",
        f"游戏进程：{_yes_no_unknown(detected.get('game_process_detected'))}",
        f"游戏网络连接：{_yes_no_unknown(detected.get('local_ip_detected'))}",
        f"Npcap 枚举设备：{len(devices)} 个",
        f"自动选择：{_format_compact_value(detected.get('recommended_device'))}",
    ]
    if devices:
        lines.append("You can choose manually; the settings page offers \u201cPick a usable NIC\u201d, so you do not need to copy the device's internal name.")
    else:
        lines.extend(
            [
                "Core enumeration error details: no protocol provided (the core returned zero devices).",
                "Filtering by NIC: the protocol didn't provide it.",
            ]
        )
    return lines


def _format_windows_support(support: Mapping[str, Any]) -> list[str]:
    if support.get("supported") is False:
        return ["", "Windows capture environment", str(support.get("reason", "This system doesn't provide Windows detection."))]
    installation = support.get("npcap_installation")
    service = support.get("driver_service")
    adapters = support.get("network_adapters")
    libraries = support.get("runtime_libraries")
    lines = ["", "Windows capture environment"]
    if isinstance(installation, Mapping):
        installed = bool(installation.get("directory_present"))
        tool_ready = bool(installation.get("installer_tool_present"))
        lines.append("Npcap installation:" + ("Detected" if installed and tool_ready else "The directory or drive tools are incomplete"))
        if installation.get("driver_log_present"):
            lines.append("Npcap driver log: available (NPFInstall.log)")
    if isinstance(service, Mapping):
        lines.append("Npcap driver service:" + _service_text(service))
    if isinstance(adapters, Mapping):
        lines.extend(_adapter_lines(adapters))
    if isinstance(libraries, list):
        lines.append("Capture DLL candidate:" + _library_text(libraries))
    return lines


def _format_next_step(detected: Mapping[str, Any], support: Mapping[str, Any]) -> list[str]:
    devices = capture_device_names(detected)
    if devices:
        if detected.get("recommended_device") is None:
            return [
                "",
                "Next Step",
                "No automatic recommendation was obtained; pick one item under \u201cInventory Sync > Capture NIC\u201d and save, then retry.",
            ]
        return ["", "Next Step", "The capture environment meets the enumeration conditions; if sync still fails, report a sync-stage error."]

    installation = support.get("npcap_installation")
    service = support.get("driver_service")
    adapters = support.get("network_adapters")
    if isinstance(installation, Mapping) and not installation.get("installer_tool_present"):
        action = "Npcap installation is incomplete: repair or reinstall Npcap as administrator, then restart Windows after completion."
    elif isinstance(service, Mapping) and service.get("state") == "missing":
        action = "未发现 Npcap 驱动服务：修复或重装 Npcap，完成后重启 Windows。"
    elif isinstance(service, Mapping) and _service_state(service).casefold() != "running":
        action = "Npcap driver is not running: first check service errors and NPFInstall.log, then repair or reinstall Npcap."
    elif isinstance(adapters, Mapping) and adapters.get("state") == "ok" and not adapters.get("active_count"):
        action = "Windows did not detect an enabled network adapter; connect and enable an actual Wi-Fi or Ethernet network, then retry."
    else:
        action = (
            "Windows already has Npcap/NIC clues, but the core enumerated zero: check the VPN, accelerator, virtual NIC and endpoint-protection network filter drivers; submit this report along with NPFInstall.log."
        )
    return ["", "Next Step", action]


def _format_core_error(result: Mapping[str, Any]) -> list[str]:
    lines = [
        "",
        "Core call failed.",
        f"错误类别：{result.get('error_type', '未知')}",
        f"错误码：{result.get('domain_code') or result.get('rpc_code') or 'Not provided'}",
        f"信息：{result.get('error', '未知')}",
    ]
    stderr = result.get("stderr")
    if isinstance(stderr, list) and stderr:
        lines.append("Core output:" + " | ".join(str(item) for item in stderr[-3:]))
    return lines


def _service_state(service: Mapping[str, Any]) -> str:
    details = service.get("details")
    return str(details.get("State") or "未知") if isinstance(details, Mapping) else "未知"


def _service_text(service: Mapping[str, Any]) -> str:
    if service.get("state") == "missing":
        return "Not found"
    if service.get("state") != "ok":
        return "Query failed:" + str(service.get("error", "Reason not provided"))
    details = service.get("details")
    if not isinstance(details, Mapping):
        return "The query returned an invalid result."
    return f"{_service_state(service)}（启动方式 {details.get('StartMode', '未知')}）"


def _adapter_lines(adapters: Mapping[str, Any]) -> list[str]:
    if adapters.get("state") != "ok":
        return ["Windows NIC: query failed:" + str(adapters.get("error", "Reason not provided"))]
    active_hardware = adapters.get("active_hardware_count", 0)
    active_total = adapters.get("active_count", 0)
    lines = [
        f"Windows 已启用实体网卡：{active_hardware} 个"
        f"（全部已启用适配器 {active_total} 个，共 {adapters.get('adapter_count', 0)} 个）"
    ]
    items = adapters.get("adapters")
    if isinstance(items, list):
        for item in items:
            if (
                isinstance(item, Mapping)
                and item.get("hardware")
                and str(item.get("status", "")).casefold() == "up"
            ):
                lines.append(f"  - {item.get('name', '未知')}：{item.get('description', '未知')}")
    return lines


def _library_text(libraries: list[Any]) -> str:
    if not libraries:
        return "Not found in common locations"
    values = []
    for library in libraries:
        if isinstance(library, Mapping):
            values.append(f"{library.get('location')}\\{library.get('file')}#{library.get('sha256_prefix')}")
    return "；".join(values) if values else "The query result is invalid."


def _yes_no_unknown(value: object) -> str:
    if value is True:
        return "Detected"
    if value is False:
        return "Not found"
    return "The core wasn't provided."


def _format_compact_value(value: object) -> str:
    if value is None:
        return "None"
    if isinstance(value, str):
        return value
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def _compact_rpc_data(value: Mapping[str, Any]) -> dict[str, Any]:
    return {key: value[key] for key in ("domain_code", "retryable") if key in value}
