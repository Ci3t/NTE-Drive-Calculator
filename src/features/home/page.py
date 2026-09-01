# 构建并刷新 2.1 首页工作台。
"""构建并刷新 2.1 首页工作台。"""

from __future__ import annotations

from typing import Any

from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import (
    QFrame,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QScrollArea,
    QVBoxLayout,
    QWidget,
)

from src.app.theme import themed_style
from src.services.game_ui_asset_catalog import GameUiAssetCatalog
from src.ui.dashboard_widgets import metric_card, set_status_badge


_SYNC_ERROR_GUIDANCE = {
    "NPCAP_NOT_FOUND": (
        "Cause: Npcap is not installed, or the system cannot load the Npcap driver.\nFix: open \u201cEnvironment Setup\u201d, download and install Npcap 1.88 in the Npcap area, then restart inventory sync."
    ),
    "GAME_PROCESS_NOT_FOUND": (
        "Cause: no running game process was found.\nFix: start the game and stay on the login page, then restart inventory sync."
    ),
    "CAPTURE_DEVICE_NOT_FOUND": (
        "Cause: the configured capture NIC does not exist, or no usable NIC is available for the game connection.\nFix: clear the capture NIC under \u201cInventory Sync\u201d to restore auto-selection, or fill in the current working NIC and retry."
    ),
    "SYSTEM_PROBE_FAILED": (
        "Cause: Windows network or process detection failed.\nFix: close the game and this program and reopen; if it still fails, check for security-software blocking, and try running as administrator."
    ),
    "CAPTURE_ALREADY_RUNNING": (
        "Cause: a capture task already exists in nte-core.\nFix: click \u201cStop Sync\u201d first; if the status does not reset, restart this program and sync again."
    ),
    "CAPTURE_NOT_RUNNING": ("Cause: the nte-core capture session has stopped.\nFix: click \u201cStart Inventory Sync\u201d to re-establish the session."),
    "PROTOCOL_VERSION_MISMATCH": (
        "Cause: this program's protocol version does not match nte-core.\nFix: reinstall the full program from the same release package; do not mix an older nte-core.exe."
    ),
    "HANDSHAKE_REQUIRED": (
        "Cause: the initialization handshake between this program and nte-core did not complete.\nFix: restart this program; if it still fails, reinstall the full release package."
    ),
    "INVENTORY_NOT_READY": (
        "Cause: complete inventory data has not been captured yet.\nFix: start sync from the game login page, then enter the game and wait for the inventory count to stabilize."
    ),
    "NteCoreNotFoundError": ("Cause: nte-core.exe is missing from the program folder.\nFix: reinstall the full release package; do not run a copied standalone executable."),
    "NteCoreTimeoutError": (
        "Cause: nte-core did not respond in time.\nFix: restart this program; if it still fails, check whether security software is blocking nte-core.exe."
    ),
    "NteCoreProcessError": (
        "Cause: nte-core.exe could not start, or exited abnormally after starting.\nFix: check security-software quarantine records and program-folder permissions, then reinstall the full release package."
    ),
    "SNAPSHOT_SAVE_FAILED": (
        "Cause: a stable inventory was received but could not be written to the current account database.\nFix: check write permissions and free disk space for the account-data folder; the background will retry automatically."
    ),
}


def inventory_sync_error_guidance(error_code: str | None, error: str | None) -> str:
    """Translate sync failures into concrete user actions while retaining diagnostics."""
    code = str(error_code or "").strip()
    if code in _SYNC_ERROR_GUIDANCE:
        return _SYNC_ERROR_GUIDANCE[code]
    detail = str(error or "").lower()
    if "permission denied" in detail or "access is denied" in detail:
        return "Cause: this program lacks permission to start the component or write account data.\nFix: check program and account-data-folder permissions, and try running as administrator."
    if "database is locked" in detail:
        return (
            "Cause: the current account database is in use by another program or a leftover process of this program.\nFix: close other NTE Drive Calc windows, restart this program, then sync."
        )
    if "no space" in detail or "disk full" in detail:
        return "Cause: not enough disk space.\nFix: free space on the program drive or account-data drive, then sync again."
    return (
        "Cause: an uncategorized error occurred in the inventory-sync component.\nFix: stop and restart sync first; if it still fails, check the technical details and log below, then report the full error."
    )


def _section(title: str, description: str = "") -> tuple[QFrame, QVBoxLayout]:
    card = QFrame()
    card.setObjectName("card")
    layout = QVBoxLayout(card)
    layout.setContentsMargins(20, 16, 20, 16)
    layout.setSpacing(10)
    title_label = QLabel(title)
    title_label.setObjectName("cardTitle")
    layout.addWidget(title_label)
    if description:
        subtitle = QLabel(description)
        subtitle.setWordWrap(True)
        subtitle.setStyleSheet(themed_style("color:#8b949e;font-size:12px"))
        layout.addWidget(subtitle)
    return card, layout


def build_home_page(window) -> QScrollArea:
    page = QWidget()
    page.setObjectName("homePage")
    scroll = QScrollArea()
    scroll.setWidgetResizable(True)
    scroll.setWidget(page)

    root = QVBoxLayout(page)
    root.setContentsMargins(22, 18, 22, 22)
    root.setSpacing(16)

    hero = QFrame()
    hero.setObjectName("homeHero")
    hero.setStyleSheet(themed_style("QFrame#homeHero{background:#10243f;border:1px solid #1f6feb;border-radius:12px}"))
    hero_layout = QHBoxLayout(hero)
    hero_layout.setContentsMargins(22, 18, 22, 18)
    title_column = QVBoxLayout()
    title = QLabel("NTE Drive Calc 2.1 Workbench")
    title.setStyleSheet(themed_style("color:#f0f6fc;font-size:21px;font-weight:700"))
    window.home_account_label = QLabel("Reading account data\u2026")
    window.home_account_label.setStyleSheet(themed_style("color:#8b949e;font-size:12px"))
    title_column.addWidget(title)
    title_column.addWidget(window.home_account_label)
    hero_layout.addLayout(title_column)
    hero_layout.addStretch()
    # 工作台的后台监听提示使用残虹头像，避免与角色功能中的默认示例混淆。
    hero_icon_path = GameUiAssetCatalog(
        window.app_context.paths.asset_dir / "game_ui"
    ).character_icon(1036)
    if hero_icon_path is not None:
        hero_icon = QLabel()
        hero_icon.setFixedSize(72, 72)
        hero_icon.setPixmap(
            QPixmap(str(hero_icon_path)).scaled(
                72,
                72,
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation,
            )
        )
        hero_icon.setStyleSheet("background:transparent")
        hero_layout.addWidget(hero_icon)
    window.home_sync_badge = QLabel("Not started")
    window.home_sync_badge.setAlignment(Qt.AlignCenter)
    set_status_badge(window.home_sync_badge, "Not started", "neutral")
    hero_layout.addWidget(window.home_sync_badge)
    root.addWidget(hero)

    metrics = QGridLayout()
    metrics.setHorizontalSpacing(12)
    metrics.setVerticalSpacing(12)
    definitions = (
        ("inventory", "Stable inventory", "Waiting for the first sync"),
        ("module", "驱动", "Original game UID"),
        ("core", "卡带", "Original game UID"),
        ("equipped", "Equipped", "By the current stable snapshot"),
        ("plans", "Loadout plan", "Save to the current account"),
        ("characters", "Character data", "From the bundled static database"),
    )
    window.home_metric_labels = {}
    for index, (key, label, subtitle) in enumerate(definitions):
        card, value_label, subtitle_label = metric_card(label, "—", subtitle)
        window.home_metric_labels[key] = (value_label, subtitle_label)
        metrics.addWidget(card, index // 3, index % 3)
    root.addLayout(metrics)

    sync_card, sync_layout = _section(
        "Backpack sync",
        "Turn off proxies and accelerators first, stay on the game login page, then start the sync and enter the game; once stable it keeps listening in the background.",
    )
    window.home_sync_detail = QLabel("nte-core has not started")
    window.home_sync_detail.setWordWrap(True)
    sync_layout.addWidget(window.home_sync_detail)
    sync_actions = QHBoxLayout()
    window.home_start_sync_button = QPushButton("Start inventory sync")
    window.home_start_sync_button.setObjectName("btnPrimary")
    window.home_start_sync_button.clicked.connect(window._start_inventory_sync)
    window.home_stop_sync_button = QPushButton("Stop sync")
    window.home_stop_sync_button.clicked.connect(window._stop_inventory_sync)
    window.home_stop_sync_button.setEnabled(False)
    environment_button = QPushButton("Environment setup")
    environment_button.clicked.connect(window._focus_environment_configuration)
    sync_actions.addWidget(window.home_start_sync_button)
    sync_actions.addWidget(window.home_stop_sync_button)
    sync_actions.addWidget(environment_button)
    sync_actions.addStretch()
    sync_layout.addLayout(sync_actions)
    root.addWidget(sync_card)

    actions_card, actions_layout = _section("Quick actions")
    actions = QHBoxLayout()
    for label, page_key in (
        ("Calculate loadout", "execute"),
        ("View plan", "equipment"),
        ("Character margin", "my_role"),
        ("Warehouse", "warehouse"),
        ("Screen identification", "identify"),
    ):
        button = QPushButton(label)
        button.clicked.connect(lambda _checked=False, key=page_key: window._go(key))
        actions.addWidget(button)
    actions.addStretch()
    actions_layout.addLayout(actions)
    root.addWidget(actions_card)

    root.addStretch()
    return scroll


def refresh_home_page(window, dashboard: dict[str, Any]) -> None:
    account = dashboard["account"]
    inventory = dashboard.get("inventory")
    window.home_account_label.setText(f"当前账号：{account['account_name']} · 数据库仅保存该账号的稳定背包与方案")

    values = {
        "inventory": int(inventory["stored_item_count"]) if inventory else 0,
        "module": int(inventory["module_count"]) if inventory else 0,
        "core": int(inventory["core_count"]) if inventory else 0,
        "equipped": int(inventory["equipped_count"]) if inventory else 0,
        "plans": int(dashboard["loadout_plan_count"]),
        "characters": int(dashboard["static"]["counts"]["character"]),
    }
    for key, value in values.items():
        window.home_metric_labels[key][0].setText(str(value))

    inventory_subtitle = window.home_metric_labels["inventory"][1]
    if inventory:
        inventory_subtitle.setText(f"快照 #{inventory['snapshot_id']} · {inventory['captured_at_utc']}")
    else:
        inventory_subtitle.setText("Waiting for the first sync")
