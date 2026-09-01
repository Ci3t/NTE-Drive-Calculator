# 采集最新版 nte-mods-plugin DLL、脚本工作区和命名管道诊断。
"""Read-only diagnostics for the in-game equipment proxy DLL."""

from __future__ import annotations

import ctypes
import hashlib
import os
from collections.abc import Mapping
from pathlib import Path
from typing import Any

from src.services.equipment_plugin_deployment import (
    EquipmentPluginDeploymentError,
    GAME_EXECUTABLE_NAME,
    MOD_SDK_CACHE_FILES,
    MOD_WORKSPACE_FILES,
    PLUGIN_FILENAME,
    game_executable,
    is_mods_plugin_dll,
    packaged_mod_workspace,
    packaged_plugin_dll,
    registered_mod_workspace,
)


# Kept in sync with upstream nte_mods_ipc.h.  WaitNamedPipe only observes
# availability and never sends an equipment request or mutates game state.
EQUIPMENT_PIPE_NAME = r"\\.\pipe\nte-mods-plugin-v7"

_PIPE_ERROR_NAMES = {
    2: "ERROR_FILE_NOT_FOUND (pipe does not exist)",
    5: "ERROR_ACCESS_DENIED (access denied)",
    121: "ERROR_SEM_TIMEOUT (pipe wait timed out)",
    231: "ERROR_PIPE_BUSY (pipe busy)",
}


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _file_details(path: Path) -> dict[str, Any]:
    result: dict[str, Any] = {"path": str(path), "exists": path.is_file()}
    if not path.is_file():
        return result
    try:
        result["size"] = path.stat().st_size
        result["sha256"] = _sha256(path)
    except OSError as exc:
        result["read_error"] = str(exc)
    return result


def probe_equipment_pipe() -> dict[str, Any]:
    """Inspect the fixed plugin pipe without claiming a connection instance.

    ``WaitNamedPipeW(..., 0)`` is non-mutating.  A busy response is useful: it
    means the pipe has been created by the game-side plugin, even though it is
    not currently free for a new connection.
    """

    result: dict[str, Any] = {"name": EQUIPMENT_PIPE_NAME, "supported": os.name == "nt"}
    if os.name != "nt":
        result.update({"state": "unsupported", "message": "Only Windows named-pipe diagnostics are supported"})
        return result
    try:
        kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
        wait_named_pipe = kernel32.WaitNamedPipeW
        wait_named_pipe.argtypes = (ctypes.c_wchar_p, ctypes.c_uint32)
        wait_named_pipe.restype = ctypes.c_int
        if wait_named_pipe(EQUIPMENT_PIPE_NAME, 0):
            result.update({
                "state": "available",
                "message": "Found a connectable equipment-plugin named pipe.",
            })
            return result
        error_code = ctypes.get_last_error()
    except OSError as exc:
        result.update({"state": "probe_error", "message": f"无法调用 Windows 命名管道诊断：{exc}"})
        return result

    error_name = _PIPE_ERROR_NAMES.get(error_code, f"Windows 错误 {error_code}")
    if error_code == 2:
        state = "missing"
        message = "No equipment-plugin named pipe was found: the DLL is not loaded into the current game process, the plugin failed to initialize, or the DLL uses another IPC version."
    elif error_code in {121, 231}:
        state = "busy"
        message = "Found an equipment-plugin named pipe, but no idle connection; check the fast-apply log to see if this is a timing or timeout issue."
    elif error_code == 5:
        state = "access_denied"
        message = "Named pipe access denied; check that the app and game run at the same permission level."
    else:
        state = "error"
        message = "Named-pipe probe failed; report the error code and the full diagnostics together."
    result.update({"state": state, "error_code": error_code, "error_name": error_name, "message": message})
    return result


def collect_dwmapi_diagnostics(
    *,
    game_executable_path: str | Path,
    application_root: str | Path,
    recorded_deployed_sha256: str = "",
    recorded_workspace_path: str | Path = "",
) -> dict[str, Any]:
    """Collect file/deployment/pipe facts required to debug fast apply.

    This intentionally does not call any ``equipment.*`` RPC and does not load,
    copy, replace, or delete any DLL.
    """

    result: dict[str, Any] = {
        "ok": False,
        "game_executable_input": str(game_executable_path or ""),
        "expected_game_executable": GAME_EXECUTABLE_NAME,
        "pipe": probe_equipment_pipe(),
    }
    try:
        executable = game_executable(game_executable_path)
        bundled = packaged_plugin_dll(application_root)
        bundled_workspace = packaged_mod_workspace(application_root)
    except EquipmentPluginDeploymentError as exc:
        result["error"] = str(exc)
        return result

    registered_workspace = registered_mod_workspace()
    target = executable.parent / PLUGIN_FILENAME
    bundled_info = _file_details(bundled)
    target_info = _file_details(target)
    registered_workspace_ready = bool(
        registered_workspace
        and all(
            (registered_workspace / relative).is_file()
            for relative in MOD_WORKSPACE_FILES
        )
    )
    sdk_cache: dict[str, Any] = {}
    if registered_workspace:
        sdk_cache = {
            relative.name: _file_details(registered_workspace / relative)
            for relative in MOD_SDK_CACHE_FILES
        }
    recorded_workspace = (
        Path(recorded_workspace_path).expanduser()
        if str(recorded_workspace_path or "").strip()
        else None
    )
    result.update({
        "ok": True,
        "game_executable": str(executable),
        "target_plugin": target_info,
        "bundled_plugin": bundled_info,
        "target_plugin_is_mods": bool(target.is_file() and is_mods_plugin_dll(target)),
        "bundled_plugin_is_mods": is_mods_plugin_dll(bundled),
        "bundled_workspace": str(bundled_workspace),
        "registered_workspace": str(registered_workspace or ""),
        "recorded_workspace": str(recorded_workspace or ""),
        "registered_workspace_ready": registered_workspace_ready,
        "registered_workspace_sdk_cache": sdk_cache,
        "registered_workspace_matches_record": bool(
            registered_workspace
            and recorded_workspace
            and registered_workspace.resolve() == recorded_workspace.resolve()
        ),
        "configured_deployed_sha256": str(recorded_deployed_sha256 or "").strip().lower(),
    })
    target_hash = str(target_info.get("sha256") or "")
    bundled_hash = str(bundled_info.get("sha256") or "")
    configured_hash = str(recorded_deployed_sha256 or "").strip().lower()
    result["target_matches_bundled"] = bool(target_hash and target_hash == bundled_hash)
    result["target_matches_recorded_deployment"] = bool(
        target_hash and configured_hash and target_hash == configured_hash
    )
    return result


def format_dwmapi_diagnostics(result: Mapping[str, Any]) -> str:
    """Format a copyable diagnostic report without leaking unrelated settings."""

    lines = ["NTE Drive Calc \u00b7 dwmapi equipment-plugin diagnostics"]
    if not result.get("ok"):
        lines.extend(["", "Check failed", f"原因：{result.get('error', 'No valid HTGame.exe selected')} "])
    else:
        target = result.get("target_plugin") if isinstance(result.get("target_plugin"), Mapping) else {}
        bundled = result.get("bundled_plugin") if isinstance(result.get("bundled_plugin"), Mapping) else {}
        lines.extend([
            f"游戏主程序：{result.get('game_executable', '未知')}",
            f"游戏目录 dwmapi.dll：{'存在' if target.get('exists') else 'Missing'}",
            f"游戏目录 SHA-256：{target.get('sha256', 'None')}",
            f"打包 DLL SHA-256：{bundled.get('sha256', 'None')}",
            f"游戏目录 DLL 与打包 DLL：{'Consistent' if result.get('target_matches_bundled') else 'Inconsistent or unreadable'}",
            f"游戏目录 DLL 类型：{'新版 nte-mods-plugin' if result.get('target_plugin_is_mods') else 'Missing, old version, or not this plugin'}",
            f"打包 Mod 工作区：{result.get('bundled_workspace', 'None')}",
            f"已注册 Mod 工作区：{result.get('registered_workspace') or 'None'}",
            f"已注册工作区完整性：{'Ready' if result.get('registered_workspace_ready') else 'File incomplete or unregistered'}",
        ])
        if result.get("recorded_workspace"):
            lines.append(
                "Registered workspace and this program's deployment record:"
                + ("Consistent" if result.get("registered_workspace_matches_record") else "Inconsistent")
            )
        sdk_cache = (
            result.get("registered_workspace_sdk_cache")
            if isinstance(result.get("registered_workspace_sdk_cache"), Mapping)
            else {}
        )
        sdk_binary = sdk_cache.get("NTE_SDK.bin")
        sdk_checksum = sdk_cache.get("NTE_SDK.checksum")
        sdk_binary_exists = isinstance(sdk_binary, Mapping) and bool(sdk_binary.get("exists"))
        sdk_checksum_exists = isinstance(sdk_checksum, Mapping) and bool(sdk_checksum.get("exists"))
        lines.extend([
            "Runtime SDK cache:" + ("Generated" if sdk_binary_exists else "Not generated yet"),
            "SDK verification record:" + ("存在" if sdk_checksum_exists else "Not generated yet"),
        ])
        configured_hash = str(result.get("configured_deployed_sha256") or "")
        if configured_hash:
            lines.append(
                "Game-folder DLL and this program's deployment record:"
                + ("Consistent" if result.get("target_matches_recorded_deployment") else "Inconsistent")
            )

    pipe = result.get("pipe") if isinstance(result.get("pipe"), Mapping) else {}
    lines.extend([
        "",
        "Named pipe detection",
        f"管道：{pipe.get('name', EQUIPMENT_PIPE_NAME)}",
        f"状态：{pipe.get('state', '未知')}",
        f"说明：{pipe.get('message', 'None')}",
    ])
    if pipe.get("error_name"):
        lines.append(f"系统结果：{pipe['error_name']}")
    lines.append(
        "\nNote: the new plugin auto-generates NTE_SDK.bin for the current game image and reuses it when the verification record matches; this diagnosis performs no equipment operation. The pipe \u201cpresent\u201d only means the in-game plugin has established IPC; it does not stand in for actual assembly results."
    )
    return "\n".join(lines)
