# 从 MainWindow 抽离的控制器方法。
"""Compatibility-installed MainWindow controller."""

from __future__ import annotations

from typing import Any, cast

from PySide6.QtCore import QTimer
from PySide6.QtWidgets import (
    QApplication,
    QAbstractButton,
    QDialog,
    QDialogButtonBox,
    QFileDialog,
    QInputDialog,
    QLabel,
    QMessageBox,
    QPlainTextEdit,
    QVBoxLayout,
)

from src.app.workers import WorkerThread
from src.observability.context import OperationContext
from src.observability.operation import log_event
from src.services.equipment_plugin_deployment import (
    EquipmentPluginDeploymentError,
    deploy_plugin,
    find_game_executables,
    npcap_installation_present,
    packaged_mod_workspace,
    packaged_plugin_dll,
    restore_plugin,
)
from src.services.dwmapi_diagnostics import (
    collect_dwmapi_diagnostics,
    format_dwmapi_diagnostics,
)
from src.services.nte_core_diagnostics import (
    capture_device_names,
    collect_nte_core_diagnostics,
    format_nte_core_diagnostics,
)


def _new_environment_operation(
    self: Any,
    feature: str,
) -> OperationContext:
    app_context = getattr(self, "app_context", None)
    return OperationContext.create(
        feature,
        account_id=(
            app_context.account.active_account_id
            if app_context is not None
            else None
        ),
        context_generation=(
            app_context.generation if app_context is not None else None
        ),
    )


def _refresh_equipment_plugin_status(self):
    label = getattr(self, "_npcap_status_label", None)
    if label is not None:
        label.setText(
            "Npcap: detected" if npcap_installation_present()
            else "Npcap: not detected (please install via the official installer)"
        )
    plugin_label = getattr(self, "_equipment_plugin_status_label", None)
    if plugin_label is None:
        return
    executable = getattr(self, "_equipment_plugin_game_executable_edit", None)
    bundle_label = getattr(self, "_equipment_plugin_bundle_label", None)
    if executable is None:
        return
    try:
        bundled_plugin = packaged_plugin_dll(self.app_context.paths.root)
        packaged_mod_workspace(self.app_context.paths.root)
        if bundle_label is not None:
            bundle_label.setText(f"打包插件与 Mod 脚本：{bundled_plugin}")
    except EquipmentPluginDeploymentError:
        bundled_plugin = None
        if bundle_label is not None:
            bundle_label.setText("Packed plugin missing; please reinstall the full app package.")
    if not executable.text().strip():
        plugin_label.setText("HTGame.exe not chosen yet")
    elif bundled_plugin is None:
        plugin_label.setText("The application root is missing the packaged dwmapi.dll; cannot deploy.")
    else:
        plugin_label.setText("Selected the game folder; still confirm before deploying.")

def _select_equipment_plugin_game_executable(self):
    selected, _ = QFileDialog.getOpenFileName(
        self, "Choose the game's main program", "", "HTGame.exe (HTGame.exe)"
    )
    if selected:
        self._equipment_plugin_game_executable_edit.setText(selected)
        self._refresh_equipment_plugin_status()

def _detect_equipment_plugin_game_executable(self):
    current_worker = getattr(self, "_equipment_plugin_detection_worker", None)
    if current_worker is not None and current_worker.isRunning():
        return
    button = getattr(self, "_equipment_plugin_detect_button", None)
    if button is not None:
        button.setEnabled(False)
        button.setText("Checking\u2026")
    worker = WorkerThread(target=find_game_executables, parent=self)
    self._equipment_plugin_detection_worker = worker
    operation = _new_environment_operation(self, "game_detection")
    log_event(
        "INFO",
        "environment.game_detection_started",
        "Auto-detecting game location",
        operation,
    )

    def finish(candidates):
        if button is not None:
            button.setEnabled(True)
            button.setText("Auto-detect")
        choices = [str(path) for path in candidates]
        log_event(
            "INFO",
            "environment.game_detection_succeeded",
            "Game-location detection complete",
            operation,
            candidate_count=len(choices),
        )
        if not choices:
            QMessageBox.information(
                self,
                "Detect game location",
                "HTGame.exe was not found automatically. You can fill it in manually or pick a file, using these steps:\n\n1. Right-click the game icon on the desktop and pick \u201cOpen file location\u201d. \n2. Go to Client\\WindowsNoEditor\\HT\\Binaries\\Win64 and find HTGame.exe. \n3. Right-click HTGame.exe, pick \u201cCopy file address\u201d, then paste it into the main-program box.",
            )
            return
        selected = choices[0]
        if len(choices) > 1:
            selected, accepted = QInputDialog.getItem(
                self, "Choose the game location", "Multiple HTGame.exe files detected; choose the game in use:",
                choices, 0, False,
            )
            if not accepted:
                return
        self._equipment_plugin_game_executable_edit.setText(selected)
        self._refresh_equipment_plugin_status()

    def failed(error):
        if button is not None:
            button.setEnabled(True)
            button.setText("Auto-detect")
        log_event(
            "ERROR",
            "environment.game_detection_failed",
            "Failed to auto-detect game location",
            operation,
            error=error,
        )
        QMessageBox.warning(
            self,
            "Detect game location",
            f"自动检测失败：{error}\n\n"
            "你可以手动填写或选择文件：\n"
            "1. 右键点击桌面游戏图标，选择“打开文件所在位置”。\n"
            "2. 进入 Client\\WindowsNoEditor\\HT\\Binaries\\Win64，找到 HTGame.exe。\n"
            "3. 右键点击 HTGame.exe，选择“复制文件地址”，再粘贴到游戏主程序方框。",
        )

    worker.result_ready.connect(finish)
    worker.error.connect(failed)
    worker.start()

def _open_npcap_download(self):
    self._open_url("https://npcap.com/dist/npcap-1.88.exe")

def _show_npcap_status(self):
    if npcap_installation_present():
        QMessageBox.information(
            self, "Npcap status", "Npcap detected; the environment requirement for inventory sync is satisfied."
        )
        return
    QMessageBox.warning(
        self,
        "Npcap status",
        "Npcap not detected; inventory sync cannot read game data through local core components; click \u201cDownload Npcap 1.88\u201d to finish installation, then re-check.",
    )


def _diagnose_nte_core(self):
    current_worker = getattr(self, "_nte_core_diagnostic_worker", None)
    if current_worker is not None and current_worker.isRunning():
        QMessageBox.information(self, "nte-core diagnostics", "Diagnosis in progress, please wait.")
        return
    button = getattr(self, "_nte_core_diagnostic_button", None)
    if button is not None:
        button.setEnabled(False)
        button.setText("Diagnosing\u2026")
    worker = WorkerThread(
        target=lambda: collect_nte_core_diagnostics(
            cwd=self.app_context.paths.app_dir
        ),
        parent=self,
    )
    self._nte_core_diagnostic_worker = worker
    operation = _new_environment_operation(self, "nte_core_diagnostics")
    log_event(
        "INFO",
        "environment.nte_core_diagnostics_started",
        "Start nte-core diagnostics",
        operation,
    )

    def finish(result):
        if button is not None:
            button.setEnabled(True)
            button.setText("Diagnose nte-core")
        detected = result.get("capture_detect")
        devices = capture_device_names(detected) if isinstance(detected, dict) else []
        log_event(
            "INFO",
            "environment.nte_core_diagnostics_succeeded",
            "nte-core diagnostics complete",
            operation,
            capture_device_count=len(devices),
            diagnostic_section_count=len(result),
        )
        self._show_nte_core_diagnostic_report(
            format_nte_core_diagnostics(result), devices
        )

    def failed(error):
        if button is not None:
            button.setEnabled(True)
            button.setText("Diagnose nte-core")
        log_event(
            "ERROR",
            "environment.nte_core_diagnostics_failed",
            "nte-core diagnostics failed",
            operation,
            error=error,
        )
        QMessageBox.warning(self, "nte-core diagnostics", f"诊断程序执行失败：{error}")

    worker.result_ready.connect(finish)
    worker.error.connect(failed)
    worker.start()


def _show_nte_core_diagnostic_report(
    self: Any,
    report: str,
    devices: list[str] | None = None,
) -> None:
    dialog = QDialog(self)
    dialog.setWindowTitle("nte-core diagnostics result")
    dialog.resize(720, 510)
    layout = QVBoxLayout(dialog)
    hint = QLabel(
        "The report only keeps the core, Npcap driver, NIC, and DLL clues needed for capture; it won't start capture, save raw data, or show IP/MAC addresses."
    )
    hint.setWordWrap(True)
    layout.addWidget(hint)
    content = QPlainTextEdit(dialog)
    content.setReadOnly(True)
    content.setPlainText(report)
    layout.addWidget(content, 1)
    actions = QDialogButtonBox(QDialogButtonBox.Close, parent=dialog)
    if devices:
        select_device_button = cast(
            QAbstractButton,
            actions.addButton("Pick a usable NIC", QDialogButtonBox.ActionRole),
        )

        def select_capture_device() -> None:
            selected, accepted = QInputDialog.getItem(
                dialog,
                "Pick a capture NIC",
                "Choose a network card to enable manually:",
                devices,
                0,
                False,
            )
            if not accepted:
                return
            capture_device_edit = getattr(self, "_sync_capture_device_edit", None)
            if capture_device_edit is None:
                QMessageBox.warning(
                    self,
                    "Capture NIC",
                    "The \u201cCapture NIC\u201d setting was not found; please reopen the settings page and retry.",
                )
                return
            capture_device_edit.setText(selected)
            QMessageBox.information(
                self,
                "Capture NIC",
                "The selected NIC has been filled into \u201cCapture NIC\u201d. Click \u201cSave sync settings\u201d then restart sync.",
            )

        select_device_button.clicked.connect(select_capture_device)
    copy_button = cast(
        QAbstractButton,
        actions.addButton("Copy diagnostics", QDialogButtonBox.ActionRole),
    )
    copy_button.clicked.connect(lambda: QApplication.clipboard().setText(report))
    actions.rejected.connect(dialog.reject)
    layout.addWidget(actions)
    dialog.exec()


def _diagnose_dwmapi(self):
    current_worker = getattr(self, "_dwmapi_diagnostic_worker", None)
    if current_worker is not None and current_worker.isRunning():
        QMessageBox.information(self, "dwmapi diagnostics", "Diagnosis in progress, please wait.")
        return
    executable_edit = getattr(self, "_equipment_plugin_game_executable_edit", None)
    executable = executable_edit.text().strip() if executable_edit is not None else ""
    button = getattr(self, "_dwmapi_diagnostic_button", None)
    if button is not None:
        button.setEnabled(False)
        button.setText("Diagnosing\u2026")
    preferences = getattr(self, "_ui_preferences", {}) or {}
    worker = WorkerThread(
        target=lambda: collect_dwmapi_diagnostics(
            game_executable_path=executable,
            application_root=self.app_context.paths.root,
            recorded_deployed_sha256=str(
                preferences.get("equipment_plugin_deployed_sha256") or ""
            ),
            recorded_workspace_path=str(
                preferences.get("equipment_plugin_workspace") or ""
            ),
        ),
        parent=self,
    )
    self._dwmapi_diagnostic_worker = worker
    operation = _new_environment_operation(self, "dwmapi_diagnostics")
    log_event(
        "INFO",
        "environment.dwmapi_diagnostics_started",
        "Diagnosing the equipment plugin",
        operation,
        game_executable_configured=bool(executable),
    )

    def finish(result):
        if button is not None:
            button.setEnabled(True)
            button.setText("Diagnose dwmapi")
        log_event(
            "INFO",
            "environment.dwmapi_diagnostics_succeeded",
            "Equipment plugin diagnosis complete.",
            operation,
            diagnostic_section_count=len(result),
        )
        self._show_dwmapi_diagnostic_report(format_dwmapi_diagnostics(result))

    def failed(error):
        if button is not None:
            button.setEnabled(True)
            button.setText("Diagnose dwmapi")
        log_event(
            "ERROR",
            "environment.dwmapi_diagnostics_failed",
            "Equipment plugin diagnosis failed.",
            operation,
            error=error,
        )
        QMessageBox.warning(self, "dwmapi diagnostics", f"诊断程序执行失败：{error}")

    worker.result_ready.connect(finish)
    worker.error.connect(failed)
    worker.start()


def _show_dwmapi_diagnostic_report(self: Any, report: str) -> None:
    dialog = QDialog(self)
    dialog.setWindowTitle("dwmapi equipment-plugin diagnostics result")
    dialog.resize(760, 540)
    layout = QVBoxLayout(dialog)
    hint = QLabel("The info below can be copied and sent for troubleshooting; this action won't deploy equipment, copy, or change any DLL.")
    hint.setWordWrap(True)
    layout.addWidget(hint)
    content = QPlainTextEdit(dialog)
    content.setReadOnly(True)
    content.setPlainText(report)
    layout.addWidget(content, 1)
    actions = QDialogButtonBox(QDialogButtonBox.Close, parent=dialog)
    copy_button = cast(
        QAbstractButton,
        actions.addButton("Copy diagnostics", QDialogButtonBox.ActionRole),
    )
    copy_button.clicked.connect(lambda: QApplication.clipboard().setText(report))
    actions.rejected.connect(dialog.reject)
    layout.addWidget(actions)
    dialog.exec()

def _deploy_equipment_plugin(self):
    consent = getattr(self, "_equipment_plugin_consent", None)
    if consent is None or not consent.isChecked():
        QMessageBox.warning(
            self,
            "Deploy assembly plugin",
            "Read the risk notice first, then check the box to confirm you'll use the equipment plugin at your own risk.",
        )
        return
    executable = self._equipment_plugin_game_executable_edit.text().strip()
    try:
        source = packaged_plugin_dll(self.app_context.paths.root)
        workspace_source = packaged_mod_workspace(self.app_context.paths.root)
    except EquipmentPluginDeploymentError as exc:
        QMessageBox.warning(self, "Deploy assembly plugin", str(exc))
        return
    if QMessageBox.question(
        self,
        "Confirm deploying the equipment plugin.",
        "将把应用打包的 nte-mods-plugin dwmapi.dll 复制到所选 HTGame.exe 同目录，"
        "并准备与最新版 nte-core 配套的装备 Mod 脚本。\n"
        "若目录已有同名文件，会先备份到当前账号数据目录。请先关闭游戏。\n\n"
        "该功能会介入游戏进程，但不会直接篡改游戏数据；"
        "仍可能触发游戏保护，产生兼容问题或账号风险。\n\n"
        f"游戏：{executable}\n打包插件：{source}\n脚本模板：{workspace_source}",
        QMessageBox.Yes | QMessageBox.No,
        QMessageBox.No,
    ) != QMessageBox.Yes:
        return
    operation = _new_environment_operation(self, "equipment_plugin")
    log_event(
        "INFO",
        "environment.plugin_deploy_started",
        "Deploying the equipment plugin",
        operation,
        game_executable_configured=bool(executable),
    )
    try:
        deployed = deploy_plugin(
            game_executable_path=executable,
            plugin_dll_path=source,
            application_root=self.app_context.paths.root,
            writable_workspace_path=packaged_mod_workspace(
                self.app_context.paths.root
            ),
            backup_directory=(
                self.app_context.account.account_data_root
                / "equipment_plugin_backups"
            ),
        )
        prior_workspace = str(
            self._ui_preferences.get("equipment_plugin_workspace") or ""
        )
        prior_hash = str(
            self._ui_preferences.get("equipment_plugin_deployed_sha256") or ""
        )
        registry_value_before = deployed.workspace_registry_value_before
        registry_value_existed = deployed.workspace_registry_value_existed
        if prior_hash and prior_workspace == str(deployed.workspace_path):
            registry_value_before = (
                self._ui_preferences.get(
                    "equipment_plugin_workspace_registry_value_before"
                )
                or None
            )
            registry_value_existed = bool(
                self._ui_preferences.get(
                    "equipment_plugin_workspace_registry_value_existed"
                )
            )
        self._ui_preferences.update({
            "equipment_plugin_game_executable": str(deployed.game_executable),
            "equipment_plugin_dll_source": str(source),
            "equipment_plugin_backup_path": str(deployed.backup_path or ""),
            "equipment_plugin_deployed_sha256": deployed.deployed_sha256,
            "equipment_plugin_workspace": str(deployed.workspace_path),
            "equipment_plugin_workspace_registry_value_before": registry_value_before or "",
            "equipment_plugin_workspace_registry_value_existed": registry_value_existed,
        })
        self._save_ui_preferences()
        log_event(
            "INFO",
            "environment.plugin_deploy_succeeded",
            "Equipment plugin deploy complete",
            operation,
            backup_created=bool(deployed.backup_path),
            registry_value_existed=bool(registry_value_existed),
        )
        self._equipment_plugin_status_label.setText("The latest Mod plugin and equipment script are deployed; you can restore them here before exiting the game.")
        QMessageBox.information(
            self,
            "Deploy assembly plugin",
            f"已部署 dwmapi.dll，并注册 Mod 工作区：\n{deployed.workspace_path}",
        )
    except EquipmentPluginDeploymentError as exc:
        log_event(
            "ERROR",
            "environment.plugin_deploy_failed",
            "Equipment plugin deploy failed",
            operation,
            error=exc,
        )
        QMessageBox.warning(self, "Deploy assembly plugin", str(exc))

def _restore_equipment_plugin(self):
    preferences = self._ui_preferences or {}
    executable = self._equipment_plugin_game_executable_edit.text().strip()
    deployed_sha256 = str(preferences.get("equipment_plugin_deployed_sha256") or "")
    if not executable or not deployed_sha256:
        QMessageBox.information(self, "Restore the equipment plugin", "This account has no deployable record to restore.")
        return
    if QMessageBox.question(
        self, "Restore the equipment plugin",
        "The dwmapi.dll backed up before deployment will be restored; if there is no backup, only the files deployed by this program will be removed.\nIf the Mod workspace is still held by this program, the pre-deployment registry values will also be restored.",
        QMessageBox.Yes | QMessageBox.No, QMessageBox.No,
    ) != QMessageBox.Yes:
        return
    operation = _new_environment_operation(self, "equipment_plugin")
    log_event(
        "INFO",
        "environment.plugin_restore_started",
        "Restoring the equipment plugin",
        operation,
        backup_configured=bool(preferences.get("equipment_plugin_backup_path")),
    )
    try:
        workspace_restored = restore_plugin(
            game_executable_path=executable,
            deployed_sha256=deployed_sha256,
            backup_path=preferences.get("equipment_plugin_backup_path"),
            mod_workspace_path=preferences.get("equipment_plugin_workspace") or None,
            workspace_registry_value_before=preferences.get(
                "equipment_plugin_workspace_registry_value_before"
            ) or None,
            workspace_registry_value_existed=bool(
                preferences.get("equipment_plugin_workspace_registry_value_existed")
            ),
        )
        self._ui_preferences.update({
            "equipment_plugin_backup_path": "",
            "equipment_plugin_deployed_sha256": "",
            "equipment_plugin_workspace": "",
            "equipment_plugin_workspace_registry_value_before": "",
            "equipment_plugin_workspace_registry_value_existed": False,
        })
        self._save_ui_preferences()
        log_event(
            "INFO",
            "environment.plugin_restore_succeeded",
            "Equipment plugin restore complete",
            operation,
            workspace_restored=bool(workspace_restored),
        )
        self._equipment_plugin_status_label.setText("The dwmapi.dll in the game folder has been restored.")
        QMessageBox.information(
            self,
            "Restore the equipment plugin",
            "Restoration complete."
            + (
                "and the previous Mod workspace has been restored."
                if workspace_restored
                else "The Mod workspace has been taken over by another program or does not exist; its registry values were not modified."
            ),
        )
    except EquipmentPluginDeploymentError as exc:
        log_event(
            "ERROR",
            "environment.plugin_restore_failed",
            "Equipment plugin restore failed",
            operation,
            error=exc,
        )
        QMessageBox.warning(self, "Restore the equipment plugin", str(exc))

def _focus_environment_configuration(self):
    self._go("settings")
    scroll = getattr(self, "_settings_scroll", None)
    card = getattr(self, "_environment_configuration_card", None)
    if scroll is not None and card is not None:
        QTimer.singleShot(0, lambda: scroll.verticalScrollBar().setValue(card.y()))


class EnvironmentControllerMixin:
    _refresh_equipment_plugin_status = _refresh_equipment_plugin_status
    _select_equipment_plugin_game_executable = _select_equipment_plugin_game_executable
    _detect_equipment_plugin_game_executable = _detect_equipment_plugin_game_executable
    _open_npcap_download = _open_npcap_download
    _show_npcap_status = _show_npcap_status
    _diagnose_nte_core = _diagnose_nte_core
    _show_nte_core_diagnostic_report = _show_nte_core_diagnostic_report
    _diagnose_dwmapi = _diagnose_dwmapi
    _show_dwmapi_diagnostic_report = _show_dwmapi_diagnostic_report
    _deploy_equipment_plugin = _deploy_equipment_plugin
    _restore_equipment_plugin = _restore_equipment_plugin
    _focus_environment_configuration = _focus_environment_configuration
