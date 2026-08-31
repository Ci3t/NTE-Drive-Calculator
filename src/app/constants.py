# 集中定义应用版本、链接和说明文案常量。
"""Application constants shared by UI and feature modules."""

from src.app.version import __version__


APP_VERSION = __version__
ALLOCATION_TOTAL_SCORE_AREA = 35
GITHUB_HOME_URL = "https://github.com/hxwd94666/NTE-Drive-Calculator"
GITHUB_RELEASES_URL = GITHUB_HOME_URL + "/releases"
GITHUB_LATEST_RELEASE_URL = GITHUB_RELEASES_URL + "/latest"
MIRROR_UPDATE_API = "https://mirrorchyan.com/api/resources/NTE-Drive-Calc/latest"
MIRROR_PROJECT_URL = "https://mirrorchyan.com/zh/projects?rid=NTE-Drive-Calc&channel=stable"
BILIBILI_HOME_URL = "https://b23.tv/nXJGdh3"
SUPPORT_US_URL = "https://afdian.com/a/hxwd94666"
GROUP_CHAT_NOTICE = (
    "Development is busy, so the group chat is temporarily open only to patrons. It will open to everyone after the next plan ships."
)
WORKSHOP_WEIGHT_CONFIGS_API = "https://yh.zzzmap.com/api/open/game-character/weight-configs"
QUARK_NETDISK_URL = "https://pan.quark.cn/s/82f16b845aec"
BAIDU_NETDISK_URL = "https://pan.baidu.com/s/1sPVqCpzmkQwKYCGstcZuIQ?pwd=ygke"
NETDISK_DOWNLOAD_LINKS = (
    ("Quark Drive", QUARK_NETDISK_URL),
    ("Baidu Netdisk", BAIDU_NETDISK_URL),
)

CORE_CONFIG_FILES = ("stats.json",)
ACCOUNT_USER_FILES = (
    "hotkeys.json", "update_config.json", "quick_start_seen.json", "guide_seen.json",
    "ui_preferences.json",
)

SCAN_HELP = {
    "4": "\u00b7 Use current inventory\n\u00b7 No scan or parsing\n\u00b7 Best for recompute only",
    "3": "\u00b7 Parse existing screenshots\n\u00b7 Generate inventory records\n\u00b7 Best after scanning but before parsing",
    "2": "\u00b7 Only record new equipment\n\u00b7 Append to current inventory\n\u00b7 Best for daily updates",
    "1": "\u00b7 Rescan the entire backpack\n\u00b7 Regenerate inventory records\n\u00b7 Best for first use or a full rescan",
}

DRONE_HELP = {
    "2": "\u00b7 Manually tap equipment\n\u00b7 F9 to screenshot, F10 to finish\n\u00b7 Faster and more stable\n\u00b7 Recommended for daily use",
    "1": "\u00b7 Auto-page and find NEW equipment\n\u00b7 Auto-capture screenshots\n\u00b7 Stop on the backpack home screen first",
}

OFFLINE_HELP = {
    "full": "\u00b7 Read full-scan screenshots\n\u00b7 Regenerate inventory\n\u00b7 Best when a full-scan parse was interrupted",
    "incremental": "\u00b7 Read incremental-scan screenshots\n\u00b7 Append to current inventory\n\u00b7 Best when an incremental parse was interrupted",
    "all": "\u00b7 Read every screenshot in the folder\n\u00b7 Old screenshots may be re-recorded\n\u00b7 Rescan fully if inventory looks wrong",
}
