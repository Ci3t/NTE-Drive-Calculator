# 定义主窗口侧边栏导航项。
"""Navigation metadata for the main window stack."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class NavItem:
    key: str
    label: str
    button_attr: str
    page_builder: str
    refresh_method: str | None = None
    sidebar: bool = True
    parent_key: str | None = None


NAV_ITEMS = (
    NavItem("home", "Workbench", "btn_home", "_page_home", "_refresh_home"),
    NavItem("execute", "\u26a1 Calculate", "btn_exec", "_page_execute", "_refresh_execute"),
    NavItem("equipment", "\ud83d\udc8e  Loadout", "btn_equip", "_page_equipment", "_refresh_equip"),
    NavItem("my_role", "\ud83d\udc64  Characters", "btn_my_role", "_page_my_role", "_refresh_my_role"),
    NavItem("warehouse", "\ud83d\udce6  Warehouse", "btn_warehouse", "_page_warehouse", "_refresh_warehouse"),
    NavItem(
        "identify",
        "\ud83d\udd0d  Identification",
        "btn_identify",
        "_page_identify",
        "_refresh_identify_options",
    ),
    NavItem(
        "battle_report",
        "\ud83d\udcca  Battle Reports",
        "btn_battle_report",
        "_page_battle_report",
    ),
    NavItem(
        "blueprint",
        "Character blueprint",
        "btn_blueprint",
        "_page_blueprint",
        "_refresh_blueprints",
        sidebar=False,
        parent_key="my_role",
    ),
    NavItem(
        "config",
        "Base weight",
        "btn_config",
        "_page_config",
        "_refresh_config_forms",
        sidebar=False,
        parent_key="my_role",
    ),
    NavItem("toolbox", "\ud83e\uddf0  Toolbox", "btn_toolbox", "_page_toolbox", "_refresh_toolbox"),
    NavItem("settings", "\ud83d\udd27  Settings", "btn_settings", "_page_settings"),
)


def nav_index_map() -> dict[str, int]:
    return {item.key: index for index, item in enumerate(NAV_ITEMS)}


def nav_item_by_key(key: str) -> NavItem | None:
    return next((item for item in NAV_ITEMS if item.key == key), None)


def sidebar_nav_items() -> tuple[NavItem, ...]:
    return tuple(item for item in NAV_ITEMS if item.sidebar)
