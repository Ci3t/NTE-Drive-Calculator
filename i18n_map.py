# -*- coding: utf-8 -*-
"""Translation map for the NTE Drive Calc English migration.

Two structures:
- SKIP: canonical identifiers / data keys that must stay in Chinese because they
  are used as matching keys, config keys, OCR aliases, sentinels or proper
  nouns. They are never translated.
- TRANSLATE: {chinese: english} for user-facing literals only.

The migration replaces the exact source span of each literal-position string
constant, so dict keys, set members, docstrings and f-string interpolation
remain untouched; only the matched literal text changes. Strings that are not
in TRANSLATE (deep structured diagnostic logs, SQL, regex, property_id paths)
are left untouched by construction.
"""

# ---------------------------------------------------------------------------
# SKIP: canonical data keys, stat names, OCR aliases, element names, sentinels,
# workshop IDs, proper nouns (set/character names), property path fragments.
# ---------------------------------------------------------------------------
SKIP = frozenset(
    [
        # stat names / aliases (canonical matching keys, also workshop IDs)
        "暴击率", "暴击率%", "暴击伤害", "暴击伤害%", "伤害增加", "伤害增加%",
        "攻击力", "攻击力%", "攻击力百分比", "基础攻击力", "防御力", "防御力%",
        "防御力百分比", "生命值", "生命值%", "生命值百分比", "充能效率",
        "环合强度", "倾陷强度", "治疗加成", "受治疗加成", "通用伤害增强",
        "光属性异能伤害增强", "光属性异能伤害增强%", "灵属性异能伤害增强",
        "灵属性异能伤害增强%", "咒属性异能伤害增强", "咒属性异能伤害增强%",
        "暗属性异能伤害增强", "暗属性异能伤害增强%", "魂属性异能伤害增强",
        "魂属性异能伤害增强%", "相属性异能伤害增强", "相属性异能伤害增强%",
        "心灵伤害增强", "心灵伤害增强%", "暴击几率", "暴击", "爆击率", "暴伤",
        "通用伤害", "通伤", "倾陷", "生命%", "防御%", "攻击%", "百分比生命值",
        "百分比防御力", "百分比攻击力",
        # element / stat-name fragments (canonical)
        "光", "灵", "咒", "暗", "魂", "相", "心灵", "属性", "异能伤害",
        "伤害增强", "百分比", "增加", "提升", "增强",
        # OCR aliases used as matching inputs in manual parsing
        "类型",
        # sentinels used in matching logic
        "未知", "上", "下",
        # game proper nouns: character Zero and set names
        "音速蓝刺猬", "音速索尼克", "零", "「零」", "真红：双生蝶", "小小大冒险",
        "街头拳王", "影之信条", "恶魔之血·诅咒", "静谧山庄", "缇娜的夜间酒馆",
        "创生", "覆纹", "环合", "普攻", "E技能", "Q技能", "闪避反击",
        "格挡反击", "深渊场地Buff", "载具伤害", "HP同步伤害", "未归类",
        "共享伤害", "环合·", "创生花", "覆纹追加攻击",
        # property / geometry path fragments (internal diagnostics)
        "官方模块 geometry_id", "核心主词条 property_id", "背包词条 property_id",
        "副词条优先级 property_id", "副词条黑名单 property_id",
        "属性限制 property_id", "静态数据集 dataset_id", "静态数据集 built_at_utc",
        "背包快照 captured_at_utc", "属性权重 property_id", "核心主词条 property_id",
        "背包物品 kind", "背包物品 item_id", "官方装备模板 kind",
        "官方装备模板 item_id", "官方套装 ID", "静态数据库没有官方属性 ID：",
        "静态数据库没有官方套装 ID：", "静态数据库没有已装备角色：",
        "静态数据库没有官方底盘", "静态数据库没有官方装备模板：",
        "静态数据库缺少设置默认值：", "静态数据库缺少数据集元信息",
        "静态数据库 DAO 已关闭", "静态数据库不存在：",
        "官方装备属性显示名", "静态装备属性显示名", "官方 20 格底盘",
        "官方形状坐标", "官方配装预设未参与选优",
        # structured diagnostic log lines with {}/key=value machine structure,
        # SQL literals, regex patterns and property_id paths — left unmapped.
    ]
)


# ---------------------------------------------------------------------------
# TRANSLATE: user-facing strings. f-string noun prefixes, labels, tooltips,
# buttons, placeholders, dialog messages, help text, status, diagnostics shown
# to users. Counters (个/件/张/条/格/型) are dropped or mapped per context.
# ---------------------------------------------------------------------------
TRANSLATE = {
    # ---- standard dialog buttons ----
    "确定": "OK", "取消": "Cancel", "保存": "Save", "关闭": "Close",
    "是": "Yes", "否": "No", "放弃": "Discard", "应用": "Apply",
    "重置": "Reset", "打开": "Open", "删除": "Delete", "添加": "Add",
    "完成": "Done", "下一步": "Next", "跳过": "Skip", "全选": "Select All",
    "清空": "Clear", "筛选": "Filter", "恢复": "Restore", "读取": "Read",
    "继续": "Continue", "导入": "Import", "导出": "Export",
    "新增": "Add New", "重命名": "Rename", "复制": "Copy",
    "编辑": "Edit", "查看": "View", "搜索": "Search",
    "开启": "Enable", "解除": "Unlock",

    # ---- theme labels ----
    "原主题": "Default", "黑色主题": "Black", "白色主题": "White",

    # ---- cloud / netdisk labels ----
    "夸克网盘": "Quark Drive", "百度网盘": "Baidu Netdisk",
    "Mirror 酱更新服务请求失败，请稍后重试。":
        "Mirror update service request failed; please retry shortly.",
    "Mirror 下载": "Mirror Download", "网盘下载": "Cloud Download",
    "GitHub 下载": "GitHub Download",

    # ---- scan help ----
    "· 使用现有库存\n· 不扫描、不解析\n· 适合直接重新计算":
        "· Use current inventory\n· No scan or parsing\n· Best for recompute only",
    "· 解析已有截图\n· 生成库存记录\n· 适合扫描后尚未解析":
        "· Parse existing screenshots\n· Generate inventory records\n· Best after scanning but before parsing",
    "· 只录入新装备\n· 追加到现有库存\n· 适合日常更新":
        "· Only record new equipment\n· Append to current inventory\n· Best for daily updates",
    "· 重新扫描整个背包\n· 重新生成库存记录\n· 适合首次使用或彻底重扫":
        "· Rescan the entire backpack\n· Regenerate inventory records\n· Best for first use or a full rescan",
    "· 手动点选装备\n· F9 截图，F10 完成\n· 更快、更稳定\n· 日常推荐":
        "· Manually tap equipment\n· F9 to screenshot, F10 to finish\n· Faster and more stable\n· Recommended for daily use",
    "· 自动翻页并寻找 NEW 装备\n· 自动完成截图\n· 开始前停在背包首页":
        "· Auto-page and find NEW equipment\n· Auto-capture screenshots\n· Stop on the backpack home screen first",
    "· 读取全量扫描截图\n· 重新生成库存\n· 适合全量扫描解析中断":
        "· Read full-scan screenshots\n· Regenerate inventory\n· Best when a full-scan parse was interrupted",
    "· 读取增量扫描截图\n· 追加到现有库存\n· 适合增量解析中断":
        "· Read incremental-scan screenshots\n· Append to current inventory\n· Best when an incremental parse was interrupted",
    "· 读取文件夹中的全部截图\n· 可能重复录入旧截图\n· 库存异常时请重新全量扫描":
        "· Read every screenshot in the folder\n· Old screenshots may be re-recorded\n· Rescan fully if inventory looks wrong",

    # ---- scan modes / statuses ----
    "开始视觉解析...": "Starting vision parse...", "视觉解析完成": "Vision parse complete",
    "视觉解析必须显式提供截图目录": "Vision parse requires a screenshot directory.",
    "创建 nte-core 客户端必须显式提供日志目录和应用目录":
        "Creating the nte-core client requires a log directory and application directory.",
    "不支持的全量扫描驱动：": "Unsupported full-scan driver: ",
    "全量扫描未完整结束，流水线解析结果未写入库存。":
        "The full scan did not finish; the pipeline parse was not written to inventory.",
    "系统异常退出: ": "System exited abnormally: ", "WorkerThread 异常: ": "WorkerThread exception: ",
    "ScanWorker 异常: ": "ScanWorker exception: ", "FullVisualScanParseWorker 异常: ":
        "FullVisualScanParseWorker exception: ", "FullVisualScanParseWorker 系统依赖错误: ":
        "FullVisualScanParseWorker system-dependency error: ", "原始错误: ": "Original error: ",
    "释放虚拟手柄失败: ": "Failed to release the virtual gamepad: ",
    "WorkerThread 捕获 SystemExit: ": "WorkerThread caught SystemExit: ",
    "ViGEmClient.dll 加载失败，请确认:": "Failed to load ViGEmClient.dll; please confirm:",
    "1. 已安装 ViGEmBus 驱动 (https://github.com/nefarius/ViGEmBus/releases)":
        "1. Install the ViGEmBus driver (https://github.com/nefarius/ViGEmBus/releases)",
    "2. 重启电脑后再试": "2. Restart the computer and try again",
    "尚未开始战报采集。": "Battle-report capture has not started.",
    "等待扫描后管理前台切换确认超时，将继续执行状态同步。":
        "Waited for the post-scan manager foreground switch to confirm; continuing with state sync.",
    "当前开发繁忙，无法面向群聊处理反馈，故群聊暂且只开放给打赏用户，后续开发计划完成后再公开。":
        "Development is busy, so the group chat is temporarily open only to patrons. It will open to everyone after the next plan ships.",
    "已启用扫描后管理：扫描解析后会继续计算并同步弃置/锁定状态。":
        "Post-scan management enabled; calculations and discard/lock sync run after the parse.",
    "扫描开始后不要切换排序、筛选、滚动或手动操作背包。":
        "Do not change sort, filter, scroll, or hand-manage the backpack while scanning.",
    "请先选择目标角色！": "Please select a target character first!",
    "扫描完成后，正在解析截图...": "Scan complete; parsing screenshots...",
    "扫描完成，正在等待解析进度... (": "Scan complete; waiting for parse progress... (",
    "扫描完成，正在解析 (": "Scan complete; parsing (",
    "正在取消解析，等待当前截图处理完成...": "Cancelling parse; waiting for the current screenshot to finish...",
    "扫描中没有新装备，无需解析。": "No new equipment captured while scanning; nothing to parse.",
    "扫描完成但没有捕获新装备": "Scan complete with no new equipment captured",
    "全量扫描前请先填写库存数量。": "Please fill in the inventory count before the full scan.",
    "库存数量必须在 1-2000 之间。": "Inventory count must be between 1 and 2000.",
    "全部截图解析会读取文件夹根目录下所有截图，可能导致旧截图重复写入库存。":
        "Full-screenshot parse reads every screenshot in the folder root, which may re-record old screenshots.",
    "如若产生库存异常，请重新全量扫描。": "If inventory looks wrong, please rescan fully.",
    "确定继续吗？": "Proceed?", "扫描后管理配置无效": "Invalid post-scan management config",
    "全量视觉扫描解析不完整": "Full vision-scan parse is incomplete",
    "扫描结果不完整": "Scan result is incomplete", "视觉库存快照写入失败": "Vision inventory snapshot write failed",
    "库存写入失败": "Inventory write failed", "失败截图已移动到 failed 文件夹 ":
        "Failed screenshots moved to the 'failed' folder: ", "增量截图已改名接入全量序列 ":
        "Incremental screenshots renamed to join the full-scan sequence: ",
    "本次未配置角色优先级，已仅生成/更新 SQLite 背包快照，未进行配装计算。":
        "No character priority configured; only the SQLite inventory snapshot was generated/updated, no loadout calculation.",
    "点击“确定”后程序会最小化并准备开始全量扫描。":
        "After clicking OK the app will minimize and prepare for the full scan.",
    "请切换至游戏的驱动仓库页面。": "Please switch to the game's driver warehouse page.",
    "用户取消扫描补录": "User cancelled scan re-entry", "补录已取消": "Re-entry cancelled",
    "本次全量视觉扫描未写入 SQLite 背包快照。": "This full vision scan did not write a SQLite inventory snapshot.",
    "扫描补录失败": "Scan re-entry failed", "补录失败": "Re-entry failed",
    "本次结果未切换 SQLite 当前库存快照。": "This result did not switch the SQLite current-inventory snapshot.",
    "全量扫描前请先填写库存数量。": "Please fill in the inventory count before the full scan.",
    "请把列表滚动到顶部；程序会在倒计时后按网格随机偏移点击并滚动遍历截图。":
        "Scroll the list to the top; after the countdown the app clicks with random grid offsets and scrolls through the screenshots.",
    "请确保选中第一排第一个驱动；程序会在倒计时后接管虚拟手柄遍历截图。":
        "Make sure the first drive in the first row is selected; after the countdown the app takes over the virtual gamepad to page through.",
    "补录待识别装备失败: ": "Failed to re-entry the pending-to-identify equipment: ",

    # ---- scan/parse progress ----
    "库存数量:": "Inventory count:", "操作方式:": "Operation:",
    "鼠标扫描（默认）": "Mouse scan (default)", "虚拟手柄扫描（兜底）": "Virtual gamepad scan (fallback)",
    "无人机模式:": "Drone mode:", "半自动模式（推荐）": "Semi-auto mode (recommended)",
    "全自动模式": "Fully auto mode", "计算结果": "Calculation results",
    "双线程处理说明": "Multi-threading notes", "· 鼠标与虚拟手柄均边扫描边解析，速度更快":
        "· Both mouse and virtual gamepad parse while scanning for faster results",
    "· 使用标准解析线程；出现卡顿、重启或异常时请关闭":
        "· Uses the standard parse thread; turn it off if you see stutters, restarts, or anomalies",
    "异常兼容模式说明": "Exception-compatibility mode notes",
    "· 此模式使用低负载串行解析": "· This mode uses low-load serial parsing",
    "· 此模式会进一步放慢点击、滚轮和解析节奏": "· This mode further slows clicks, scrolling and parsing",
    "· 开启后关闭双线程处理": "· Turn off multi-threading when enabling this",
    "· 出现卡顿、回跳或漏扫时使用": "· Use when you see stutters, jumps, or missed scans",
    "扫描模式说明": "Scan mode notes", "离线解析说明": "Offline-parse notes",
    "增量模式说明": "Incremental-mode notes", "设置": "Settings",
    "筛选设置说明": "Filter-settings help",
    "对已选类型：仅已选品质会进入角色管理筛选，其他品质会被过滤；未选类型按默认规则处理。":
        "For the selected type: only the selected grades enter the character-management filter; other grades are filtered out; unselected types follow the default rule.",
    "词条自选和暴击率上限功能仅限于角色优先或增量更新模式。请切换分配策略，或清空卡带主词条自选、驱动词条自选和暴击率上限。":
        "Self-selected stats and the crit-rate cap apply only to character-priority or incremental-update modes. Change the allocation strategy, or clear the tape-main-stat selection, drive-stat selection and crit-rate cap.",
    "暂无可汇总属性": "No attributes to summarize", "属性伤害": "Attribute damage",
    "无变化": "No change", "旧": "Old", "新": "New", "暂无属性变化": "No attribute changes",
    "对比": "Compare", "本次配装与已保存方案没有装备变动。":
        "This loadout has no equipment changes vs. the saved plan.", "配装变动：": "Loadout changes: ",
    "卸下：": "Remove: ", "换上：": "Apply: ", "（无需卸下）": "(no removal needed)",
    "（无需换上）": "(no apply needed)", "刷新配装页面时缺少可选 UI 状态，已忽略: ":
        "Missing optional UI state while refreshing the loadout page; ignored: ",
    "未选择角色": "No character selected", "点击移出当前优先级；拖动可调整顺序":
        "Click to remove from the current priority; drag to reorder", "优先级存档说明":
        "Priority-archive notes", "》：严格优先；》》：批次边界；＝：同批次平级。点击循环切换。":
        "》: strict priority；》》: batch boundary；＝: same-batch peer. Click to cycle.",
    "· 保存：记住当前顺序和配置": "· Save: remember the current order and config",
    "· 读取：打开上次保存的内容": "· Read: open the last saved content",
    "· 重置：清空当前选择": "· Reset: clear the current selection",
    "· 恢复：找回本次重置前的内容": "· Restore: recover what existed before this reset",
    "· 黑名单：默认带有任一黑名单词条的驱动不参与配装；开启“黑名单为零权重”后不再硬过滤，黑名单词条按 0 分计入驱动 Top-K 评分":
        "· Blacklist: drives with any blacklisted stat are excluded by default; after enabling “blacklist → zero weight” they are no longer hard-filtered and score 0 in drive Top-K",
    "· 卡带主词条：只使用选中的主词条": "· Tape main stat: use only the selected main stat",
    "· 副词条：越靠前越优先；无解时逐层放宽，最后回到完整候选池":
        "· Sub stat: earlier ranks higher; on no solution, relax layer by layer back to the full candidate pool",
    "· 优先级一致：改为按命中数量选择": "· Equal priority: switch to selecting by hit count",
    "· 最低生效等级：只让达到该等级的装备使用词条自选":
        "· Minimum applicable grade: only equipment at this grade may use stat self-selection",
    "· 不限制评分等级：所有评分都可参与": "· No grade limit: all scores can participate",
    "· 统计：5% 基础 + 空幕词条 + 额外驱动加成": "· Statistics: 5% base + hollow stat + extra-drive bonus",
    "· 不含弧盘、角色成长、武器和其他 Buff": "· Excludes arc plates, character growth, weapons and other buffs",
    "· 留空不限制；未达标时优先补暴击，最终仍未达标则方案无效":
        "· Leave blank for no limit; if unmet, fill crit first, then the plan is invalid",
    "· 留空不限制；超过上限的方案无效": "· Leave blank for no limit; plans over the cap are invalid",
    "· 四件套：凑齐目标套装的 4 个驱动形状": "· Four-piece: complete the 4 drive shapes of the target set",
    "· 二件套：凑齐其中 2 个，其余位置优先使用额外形状":
        "· Two-piece: complete 2 of them; other slots prefer extra shapes",
    "· 无效果：不强求套装，优先使用额外形状": "· No set effect: don't force a set; prefer extra shapes",
    "· 未设置时默认使用四件套": "· Defaults to four-piece when unset",
    "词条自选说明": "Stat self-selection notes", "套装效果说明": "Set-effect notes",
    "恢复优先级": "Restore priority", "读取优先级配置失败：": "Failed to read priority config: ",
    "启动分配工作线程...": "Starting allocation worker...", "分配线程已启动": "Allocation thread started",
    "当前配装尚未保存": "Current loadout not saved yet",
    "重新执行计算会覆盖当前计算结果，是否先保存当前配装？":
        "Re-running will overwrite the current results. Save the current loadout first?",
    "不再提醒": "Don't remind again", "不保存": "Don't save", "发生错误:": "Error: ",
    "分配功能缺少 AppContext 或显式路径依赖":
        "Allocation is missing AppContext or an explicit path dependency",
    "尚无官方背包数据，请先完成背包同步并生成稳定快照。":
        "No official inventory data yet; complete the sync and generate a stable snapshot first.",
    "使用官方背包稳定快照 ": "Using the official stable inventory snapshot ",
    " 件（其中弃置标记 ": " pieces (", " 件，符合过滤条件时仍参与计算）":
        ", still counted toward the calculation)", "分配计算完成: result_type=":
        "Allocation computation finished: result_type=", "渲染失败": "Render failed",
    "选择保存槽位": "Choose a save slot", "保存方案": "Save plan",
    "本次计算未绑定官方背包快照，请重新执行计算。":
        "This calculation is not bound to an official stable snapshot; re-run the calculation.",
    "本次计算没有可保存的有效方案。": "This calculation has no valid saveable plan.",
    "已归档 ": "Archived ", " 张已保存配装的截图。": " archived loadout screenshot(s).",
    "尚无稳定背包快照，请先在首页启动背包同步并进入游戏。":
        "No stable snapshot yet; start the backpack sync on the home page and enter the game first.",
    "配装锁定已保留 ": " Loadout lock retained ", " 个已选角色、排除 ":
        " selected character(s), excluded ", " 件装备：": " piece(s) of equipment: ",
    "读取 SQLite 配装差异失败，改用无数据库兼容基线：":
        "Failed to read SQLite loadout differences; using a no-database compatibility baseline: ",
    "] 的计算结果保存到：": "'s results saved to: ", "] 选择的槽位已锁定，不能覆盖。":
        "] slot is locked and cannot be overwritten.", "本次计算缺少配装锁定快照，请重新执行计算。":
        "This calculation is missing a loadout-lock snapshot; re-run the calculation.",
    "计算快照与配装锁定快照不一致，请重新执行计算。":
        "The calculation snapshot and the lock snapshot differ; re-run the calculation.",
    "已将 ": "Saved ", " 个方案保存到官方 SQLite 数据库，并同步到角色与配装页面。":
        " plan(s) to the official SQLite database and synced to the character and loadout pages.",
    "（已锁定）": "(locked)", "计算方案：": "Calculation plan: ",
    "保存槽位不存在或不属于角色 [": "Save slot does not exist or does not belong to character [",
    "倾陷、环境、共享及未归因伤害": "Collapse, environment, shared and unattributed damage",
    "总伤害  ": "Total damage ", "% 半场伤害": "% half-field damage",
    "当前范围内没有公共其他伤害": "No public other-damage in the current range",
    "暂无伤害数据": "No damage data yet", "删除战报": "Delete battle report",
    "确定删除这条战报吗？删除后不能恢复。": "Delete this battle report? This cannot be undone.",
    "用户删除战报记录": "User deleted the battle-report record",
    "更新战报保留状态": "Update battle-report retention",
    "战报采集期间不能切换账号": "You cannot switch accounts during battle-report capture",
    "已恢复上次保存的战报。": "Restored the last-saved battle report.", "战报已手动保存。":
        "Battle report manually saved.", "正在查看历史战报。": "Viewing history battle reports.",
    "战报已取消手动保存。": "Battle report manual-save cancelled.", "无法开始战报": "Cannot start battle report",
    "恢复上次战报失败": "Failed to restore the last battle report",
    "保存战报页面状态失败": "Failed to save the battle-report page state",
    "保存伤害结果失败": "Failed to save damage results", "读取历史战报失败": "Failed to read history battle reports",
    "所选战报已经不存在": "The selected battle report no longer exists",
    "读取战报详情失败": "Failed to read the battle report detail",
    "更新战报保存状态失败": "Failed to update the battle report save state",
    "删除战报失败": "Failed to delete the battle report", "刷新历史战报失败": "Failed to refresh history battle reports",
    "读取抓包设置失败，未启动战报采集：": "Failed to read capture settings; battle-report capture not started: ",
    "停止背包同步失败，未启动战报采集：": "Failed to stop the sync; battle-report capture not started: ",

    # ---- battle report headings ----
    "深渊": "Abyss", "深渊 · 第 ": "Abyss · Floor ", " 层": " ", "历史战报": "Battle report history",
    "当前账号最多保留 100 条，第 101 条淘汰最旧自动记录；手动保存最多 50 条，第 51 条淘汰最旧手动记录。":
        "The current account keeps up to 100 reports; the 101st drops the oldest auto-record; manual saves keep up to 50, dropping the oldest at the 51st.",
    "当前账号还没有已保存的战报。": "The current account has no saved battle reports.",
    "保存时间": "Save time", "伤害摘要": "Damage summary", "操作": "Actions",
    "伤害 ": "Damage ", " 命中": " hits", "无角色数据": "No character data",
    "手动保存": "Manual save", "自动保存": "Auto save", "取消保存": "Cancel save",
    "角色 ID：": "Character ID: ", "NTE 实时战报": "NTE live battle report",
    "总伤害 / 受击": "Total damage / hits", "全局战斗": "Global combat", "等待战斗数据…": "Waiting for combat data…",
    "队伍 DPS · ": "Team DPS · ", "深渊战斗": "Abyss combat", "跟随当前": "Follow current",
    "战报采集": "Battle-report capture",
    "使用 nte-core 实时统计队伍与技能伤害。采集期间会暂停背包同步，结束后自动恢复。":
        "Uses nte-core to tally team and skill damage in real time. Sync pauses during capture and resumes automatically afterward.",
    "未开始": "Not started", "开始采集": "Start capture", "结束并生成战报": "End and generate report",
    "保存伤害结果": "Save damage results", "读取历史战报": "Read history battle report",
    "显示实时悬浮窗": "Show the live floating window", "鼠标穿透": "Mouse passthrough",
    "关闭后可以拖动悬浮窗，开启后鼠标操作会落到游戏窗口。":
        "With it off you can drag the floating window; with it on, mouse input lands in the game window.",
    "角色伤害贡献": "Character damage contribution",
    "范围切换只影响角色贡献和技能伤害明细；顶部汇总始终显示整场统计。":
        "Switching range affects only character contribution and skill-detail; the top summary always shows the whole-battle totals.",
    "明细范围": "Detail range", "当前范围：等待战斗数据": "Current range: waiting for combat data",
    "技能伤害明细": "Skill damage detail",
    "按当前统计范围的累计伤害排序；技能分类来自 nte-core。":
        "Sorted by cumulative damage in the current range; skill categories come from nte-core.",
    "角色伤害构成": "Character damage breakdown",
    "按所选半场统计直伤、特殊伤害、具体环合及其他伤害；每张卡固定显示五行。":
        "By the selected half-field: direct damage, special damage, specific collapse and other damage; each card always shows five rows.",
    "数据质量：等待采集": "Data quality: waiting for capture", "上半": "First half",
    "跟随当前 · 上半": "Follow current · first half", "跟随当前 · 下半": "Follow current · second half",
    "队伍 DPS": "Team DPS", "扣除停表时间": "Minus stopwatch time", "总伤害": "Total damage",
    "当前统计范围": "Current range", "战斗时长": "Combat duration", "秒": "s", "承受伤害": "Damage taken",
    "全队": "All members", "技术详情：": "Technical details: ", "已手动保存": "Manually saved",
    "数据质量：": "Data quality: ", " 个包 · ": " packages · ", " 条伤害 · 未识别角色 ":
        " damage records · unrecognized characters ", " 条 · 未映射技能 ":
        " records · unmapped skills ", "当前范围：": "Current range: ",

    # ---- scan mode labels ----
    "第一步 · 扫描模式": "Step 1 · Scan mode", "请输入当前库存数量": "Enter the current inventory count",
    "第二步 · 角色优先级配置": "Step 2 · Character priority", "第三步 · 分配策略":
        "Step 3 · Allocation strategy",
    "角色优先 — 按角色顺序配装，优先照顾前排角色":
        "Character priority: outfit by character order, favoring front-line characters",
    "全局最优 — 追求全队总分最高，适合整体重排":
        "Global optimum: maximize the team total, best for a full reorder",
    "增量更新 — 保留已穿戴装备，只用闲置装备补配":
        "Incremental update: keep what is worn and only fill in with idle equipment",
    "⚡  开始计算": "⚡  Calculate", "保存装备锁定": "Save equipment lock",
    "直接读取库存 — 不扫描，直接重新配装": "Read inventory directly — no scan, re-outfit directly",
    "离线解析 — 解析已有截图并生成库存": "Offline parse — parse existing screenshots and generate inventory",
    "增量扫描 — 只录入新获得的装备": "Incremental scan — only record newly acquired equipment",
    "全量扫描 — 重扫背包并重建库存": "Full scan — rescan the backpack and rebuild inventory",
    "离线解析类型:": "Offline-parse type:", "全量解析": "Full parse", "增量解析": "Incremental parse",
    "全部截图解析": "All-screenshot parse", "库存数量:": "Inventory count:", "操作方式:": "Operation:",
    "设置": "Settings", "扫描": "Scan", "双线程处理": "Multi-threading",
    "异常兼容模式": "Exception-compatibility mode", "筛选设置": "Filter settings",
    "分配设置": "Allocation Settings", "查看筛选设置说明": "View filter-settings help",
    "分配类型": "Allocation type", "分配品质": "Allocation grade", "筛选设置说明": "Filter settings",
    "分配设置无效": "Invalid allocation settings", "选择保存槽位": "Choose a save slot",

    # ---- accounts manager ----
    "管理账号": "Manage Accounts", "账号名称": "Account name",
    "添加": "Add New", "保存命名": "Save name", "删除账号": "Delete account",
    "导出数据": "Export data", "导入数据": "Import data", "添加账号": "Add account",
    "请输入账号名称：": "Enter an account name:", "导出账号数据": "Export account data",
    "导入账号数据": "Import account data", "当前账号数据已导出。": "Current account data exported.",
    "账号数据已导入。": "Account data imported.", "至少需要保留一个账号。":
        "Keep at least one account.", "确定删除账号「": "Delete account '",
    "」及其库存、配装、截图等数据吗？":
        "' along with its inventory, loadouts, screenshots and other data?", "此操作不可恢复。":
        "This cannot be undone.", "导出失败：": "Export failed: ", "导入失败：": "Import failed: ",
    "默认账号": "Default account", "账号索引读取失败，使用默认账号配置: ":
        "Failed to read the account index; falling back to the default account config: ",
    "迁移旧截图失败，已跳过该文件: ": "Failed to migrate the old screenshot, skipped the file: ",

    # ---- character blueprint ----
    "生成角色图纸": "Generate character blueprint", "← 返回角色": "← Back to character",
    "搜索角色图纸（支持拼音）…": "Search character blueprints (pinyin supported)…",
    "生成图纸": "Generate blueprint",
    "图纸由本地求解器生成；官方角色读取发行模板，自建角色读取当前账号保存的底盘与默认套装。":
        "Blueprints are generated by the local solver; official characters read the packaged template, custom characters read the current account's saved chassis and default set.",
    "正在生成官方与自建角色图纸…": "Generating official and custom-character blueprints…",
    "正在组合驱动并求解盘面…": "Combining drives and solving the board…",
    "账号已切换，请重新生成角色图纸。": "Account switched; regenerate the character blueprint.",
    "已为 ": "Generated for ", " 名角色生成 ": " character(s), ", " 个图纸方案。": " blueprint plan(s).",
    " 套图纸)": " blueprint set)", "生成图纸失败。": "Blueprint generation failed.",
    "暂无可生成图纸的角色，请点击“生成图纸”。":
        "No character has a blueprint yet; click “Generate blueprint”.", "没有匹配的角色图纸。":
        "No matching character blueprint.", "仅展示前 4 套图纸；另有 ": "Only the first 4 blueprints shown; ",
    " 套可行方案未展示。": " more feasible plans are not shown.", "方案 ": "Plan ",
    " · 额外形状": " · Extra shapes", "处理基础权重页面未保存修改":
        "Handling unsaved changes on the base-weight page", "加载角色基础权重": "Load character base weights",
    "重置当前": "Reset current", "重置所有": "Reset all", "新建": "Create new", "未保存配置":
        "Unsaved configuration", "当前账号词条权重有未保存修改，是否先保存？":
        "The current account has unsaved stat weights; save them first?", "选择额外形状标签":
        "Select an extra-shape tag", "点击“保存”后写入当前账号的自建角色数据。":
        "After clicking Save, it writes to this account's custom-character data.",
    "点击“保存”后写入本机公共额外形状覆盖库，所有账号共用。":
        "After clicking Save, it writes to the shared local extra-shape override database, used by all accounts.",
    "额外形状标签": "Extra-shape tag", "无加成": "No bonus", "请选择套装": "Please select a set",
    "自建角色的默认计算套装；角色管理可在单次计算中临时调整。":
        "The default compute set for custom characters; character management can adjust it for a single calculation.",
    "默认计算套装": "Default compute set", "角色：": "Character: ",
    "  当前账号 SQLite 权重设置（初始来源：": "  Current account SQLite weight settings (initial source: ",
    "卡带主词条权重": "Tape main-stat weight", "+ 添加主词条": "+ Add main stat",
    "副词条权重": "Sub-stat weight", "+ 添加副词条": "+ Add sub-stat", "添加词条": "Add stat",
    "选择词条:": "Choose a stat:", "新建角色": "New character",
    "角色名称（也作为游戏内名称）：": "Character name (also used in-game): ",
    "卡带主词条和驱动副词条权重已保存到当前账号 SQLite；额外形状加成已保存到本机公共覆盖库，所有账号共用。":
        "Tape-main-stat and drive-sub-stat weights saved to this account's SQLite; extra-shape bonuses saved to the shared local override database, used by all accounts.",
    "选择额外形状标签；": "Select an extra-shape tag;", "额外形状加成：": "Extra-shape bonus: ",
    "选择额外形状提供的属性；": "Choose the attribute provided by the extra shape; ",
    "额外形状加成数值；": "Extra-shape bonus value; ", "暂无配置": "No config yet",
    "底盘矩阵：必须保持20格": "Chassis matrix: must keep 20 slots", "额外形状：全部账号共用 · ":
        "Extra shapes: shared by all accounts · ", "删除角色": "Delete character",
    "所有词条已添加。": "All stats added.", "确认重置权重": "Confirm resetting weights",
    "请先选择一个角色。": "Please select a character first.", "自建角色没有发行默认权重，保留当前自定义值。":
        "Custom characters have no published default weights; keeping the current custom values.",
    "] 已恢复为默认权重，后续可随新版本更新。":
        "] restored to default weights; it can update with new versions.", "已恢复 ": "Restored ",
    " 名角色的默认权重，后续可随新版本更新。": " character(s)' default weights; it can update with new versions.",
    " 有未保存修改，是否先保存？": " has unsaved changes; save them first? ",
    "已启用 ": "Enabled ", "本机覆盖": "Local override", "发行默认": "Published default",
    "自建可计算角色：没有发行模板；请在此设置默认计算套装与额外形状。":
        "Custom computable characters have no published template; set the default compute set and extra shape here.",
    "新建角色失败": "Failed to create the character", "删除 [": "Delete [",
    "] 以及它的计算偏好和配装槽位？": "'s compute preferences and loadout slots?", "删除角色失败":
        "Failed to delete the character", "将清除当前账号中 [": "This will clear from the current account [",
    "] 的自定义卡带主词条和驱动副词条权重，并恢复为当前异环工坊默认值。":
        "]['s custom tape-main-stat and drive-sub-stat weights and restore them to the current workshop defaults.",
    "额外形状标签和额外形状加成不会改变；当前未保存编辑会丢弃。":
        "Extra-shape tags and bonuses will not change; the current unsaved edits will be dropped.",
    "将清除当前账号全部 ": "This will clear the current account's ", " 名角色的自定义卡带主词条和驱动副词条权重，恢复为当前异环工坊默认值。":
        " character(s)' custom tape-main-stat and drive-sub-stat weights and restore them to the workshop defaults.",
    "此操作无法撤销；额外形状标签和额外形状加成不会改变，当前未保存编辑会丢弃。":
        "This cannot be undone; extra-shape tags and bonuses will not change and the current unsaved edits will be dropped.",
    "虚拟手柄已重置并关闭": "Virtual gamepad reset and closed", "：卡带 ": " · Tape ",
    " ，驱动 ": " · Drive ", "驱动装配鼠标送达诊断 | ":
        "Drive-assembly mouse delivery diagnosis | ", "未找到该角色的已保存装配数据。":
        "No saved assembly data found for this character.", "该角色没有可装配的卡带或驱动块。":
        "This character has no tape or drive block to assemble.", "驱动装配未启动 | 原因=没有可装配的目标角色":
        "Drive assembly not started | reason=no assemblable target character",
    "驱动装配角色扫描开始 | 目标角色=": "Drive-assembly character scan start | target=",
    " | 识别候选数=": " | identified candidates=", " | 窗口尺寸=": " | window size=",
    " | 操作区域=": " | action area=", " | 向上复位次数=5": " | reset-up count=5",
    "角色列表扫描路径 | 模式=": "Character-list scan path | mode=",
    " | 右侧下滑×2 | 首个头像 | 信息页签 | 右下角色列表按钮 | 首屏12格一次识别，随后滚轮逐行并只检查第4行；首次重复即到底":
        " | right-side swipe ×2 | first avatar | info tab | bottom-right character-list button | first screen's 12 slots identified at once, then scroll row by row checking only row 4; the first repeat means the end",
    "驱动装配随机化 | 鼠标随机化=": "Drive-assembly randomization | mouse randomization=",
    " | 点击/滚轮±3像素、离散输入延迟0~0.1秒、拖拽端点与节奏随机":
        " | click/scroll ±3px, discrete input delay 0–0.1s, drag endpoints and rhythm randomized",
    "角色列表鼠标入口已执行 | 右侧下滑×1 | 首个头像 | 信息页签 | 右下角色列表按钮":
        "Character-list mouse entry executed | right-side swipe ×1 | first avatar | info tab | bottom-right character-list button",
    "驱动装配角色扫描完成：已识别=": "Drive-assembly character scan complete: identified=",
    " ，未识别=": " , unidentified=", " ，重复=": " , repeated=",
    "角色列表扫描结果 | 停止原因=": "Character-list scan result | stop reason=",
    " | 缺少=": " | missing=", " | 当前列表索引=": " | current list index=",
    " | 将在选中首个装配角色后关闭列表": " | the list closes after the first assembly character is selected",
    "驱动装配总结果 | 已执行=": "Drive-assembly total result | executed=", " | 导航=": " | navigation=",
    " | 角色=": " | character=", " | 跳过角色=": " | skipped characters=",
    " | 校验失败=": " | verification failed=", "驱动装配计划生成 | 角色=":
        "Drive-assembly plan generation | character=", " | 可执行=": " | executable=",
    "角色路径规划完成 | 导航=": "Character path planning done | navigation=", " | 计划=": " | plan=",
    " | 缺失=": " | missing=", " | 未识别=": " | unidentified=", " | 重复=": " | repeated=",
    "角色列表格点击请求 | slot=": "Character-list slot click request | slot=",
    "驱动装配角色扫描 #": "Drive-assembly character scan #", "：匹配=": " · match=",
    " ，方式=": " , method=", " ，置信度=": " , confidence=", "角色装配计划 | 角色=":
        "Character-assembly plan | character=", " | 卡带=": " | tape=", " | 驱动=": " | drive=",
    " | 重复驱动=": " | repeated drive=", " | 顶层动作=": " | top-level action=",
    "角色路径 | 角色=": "Character path | character=", " | 起始索引=": " | start index=",
    " | 目标索引=": " | target index=", " | 手柄路径=": " | gamepad path=",
    " | 进入动作=": " | entry action=", "可装配角色：": "Assemblable characters: ",
    "装配过程截图已保存 | ": "Assembly-process screenshot saved | ", "云异环": "Cloud Heng",
    "普通鼠标": "Standard mouse", "已启用": "Enabled", "后端不支持": "Backend unsupported",
    "虚拟手柄关闭失败 | ": "Virtual gamepad close failed | ", "角色装配计划不可用 | 角色=":
        "Character-assembly plan unavailable | character=", " | 原因=": " | reason=",
    "驱动装配目标 | 角色=": "Drive-assembly target | character=", " | 块=": " | block=",
    " | 形状=": " | shape=", " | 品质=": " | grade=", " | 套装=": " | set=", " | 副词条=": " | substat=",
    " | 格子=": " | slot=", " | 质心=": " | centroid=", " | 目标=": " | target=",
    " | 状态筛选=": " | status filter=", "角色识别静态角色库不可用，将仅使用方案与模板候选 | ":
        "Static-character library unavailable for role recognition; using plan and template candidates only | ",
    "不可装配": "Not assemblable", "无法创建装配过程截图目录 | 路径=":
        "Cannot create the assembly-process screenshot directory | path=",
    "保存装配过程截图失败 | 标签=": "Failed to save the assembly-process screenshot | tag=",
    "截取装配过程页面失败 | 标签=": "Failed to capture the assembly-process page | tag=",
    "未识别": "Unidentified", "锁定/弃置/其他": "Lock/discard/other", "未筛选": "Unfiltered",
    "角色装配开始 | 角色=": "Character assembly start | character=", "角色装配结束 | 角色=":
        "Character assembly end | character=", " | 已执行=": " | executed=", " | 跳过=": " | skipped=",
    "装配遍历执行开始 | 计划角色=": "Assembly traversal start | planned character=",
    " | 重复角色=": " | repeated character=", "装配遍历执行结束 | 导航动作=":
        "Assembly traversal end | navigation action=", " | 角色报告=": " | character report=",
    "动作=": "action=", "角色路径执行 | 角色=": "Character path execution | character=",
    " 无法校验 | 原因=后端不支持截图": " cannot verify | reason=backend does not support screenshots",
    " 无法校验 | 原因=缺少重试坐标 | target=": " cannot verify | reason=missing retry coordinates | target=",
    " 未采集基线 | 原因=": " baseline not captured | reason=", " 未采集基线 | 原因=目标采样无效 | target=":
        " baseline not captured | reason=target sample invalid | target=",
    "装配动作跳过 | 角色=": "Assembly action skipped | character=",
    " | 原因=动作不受支持或前置检测失败": " | reason=action unsupported or pre-check failed",
    "未指定": "Not specified", " 无法校验 | 原因=截图失败 | 异常=":
        " cannot verify | reason=screenshot failed | exception=", " 未采集基线 | 原因=截图失败 | 异常=":
        " baseline not captured | reason=screenshot failed | exception=",
    "重复装备状态筛选已执行 | 角色=": "Repeated-equipment status filter executed | character=",
    " | 分组=": " | group=", " | 状态=": " | status=", "角色装配跳过 | 角色=":
        "Character assembly skipped | character=", " | 原因=未找到对应装配计划":
        " | reason=no matching assembly plan found", "后端不支持截图": "Backend unsupported screenshots",
    "缺少目标坐标": "Missing target coordinates", "角色装配校验失败 | 角色=":
        "Character-assembly verification failed | character=", " | 详情=": " | detail=",
    "未分组": "Un grouped", "装配动作记录回调失败 | ": "Assembly-action record callback failed | ",
    "未知鉴定类型: ": "Unknown identification type: ", "未选择驱动形状": "No drive shape selected",
    "鉴定候选未找到形状，跳过: ": "Identification candidate has no shape, skipping: ",
    "整图鉴定解析失败: ": "Whole-image identification parse failed: ", "标准区域强制鉴定解析未命中，切换整图识别: ":
        "Standard-zone mandatory identification did not match; switching to whole-image recognition: ",
    "标准区域鉴定解析未命中，切换整图识别: ":
        "Standard-zone identification did not match; switching to whole-image recognition: ",
    "读取现有库存签名失败，跳过仓底首图库存去重: ":
        "Failed to read the existing inventory signature, skipping the bottom-first-scan inventory de-duplication: ",

    # ---- drive assembly (user messages) ----
    "缇娅的夜间酒馆": "Tia's Night Tavern", "Blue/蓝色": "Blue", "Purple/紫色": "Purple",
    "Gold/Orange/橙色": "Gold/Orange", "未知品质: ": "Unknown grade: ", "。可用品质: ":
        " Available grades: ", "未知卡带主词条: ": "Unknown tape main stat: ", "。可用主词条: ":
        " Available main stats: ", "未知卡带副词条: ": "Unknown tape sub-stat: ",
    "。可用副词条: ": " Available sub-stats: ", "未知驱动块外形: ": "Unknown drive-block shape: ",
    "。可用外形: ": " Available shapes: ", "未知套装: ": "Unknown set: ", "。可用套装: ":
        " Available sets: ", "倒带执行已停止": "Rewind execution stopped",
    "应用倒带方案需要恰好 8 个驱动候选": "Applying a rewind plan requires exactly 8 drive candidates",
    "未映射的倒带驱动形状: ": "Unmapped rewind-drive shape: ", "未识别到 ": "Did not identify ",
    " 的倒带货币数量": "'s rewind-currency count", " 的定制十连价格": "'s custom ten-pull price",
    "倒带自选页截图格式无效": "Invalid screenshot format for the rewind self-select page",
    "倒带自选页未形成完整的 12 种驱动形状匹配":
        "The rewind self-select page did not form a complete 12-shape drive match",
    "倒带自选页候选槽位应为 ": "The rewind self-select page should have ", " 个，实际为 ":
        " slots, but has ", "倒带自选页形状识别置信度不足（": "Rewind self-select shape confidence is insufficient (",
    "；总分 ": "; total score ", "原因：未安装 Npcap，或系统无法加载 Npcap 驱动。":
        "Cause: Npcap is not installed, or the system cannot load the Npcap driver.",
    "处理：点击“环境配置”，在 Npcap 区下载并安装 Npcap 1.88；安装完成后重新启动背包同步。":
        "Fix: click “Environment setup”, download and install Npcap 1.88 in the Npcap area; after installing, restart the sync.",
    "原因：未检测到正在运行的游戏进程。": "Cause: no running game process detected.",
    "处理：先启动游戏并停留在登录页，再重新启动背包同步。":
        "Fix: start the game and stay on the login page, then restart the sync.",
    "原因：设置的抓包网卡不存在，或当前没有可用于游戏连接的网卡。":
        "Cause: the configured capture network card does not exist, or none is available for the game connection.",
    "处理：在设置的“背包同步”中清空抓取网卡以恢复自动选择，或填写当前有效网卡后重试。":
        "Fix: clear the capture network card in Settings → Backpack sync to restore auto-selection, or fill in a valid network card and retry.",
    "原因：Windows 网络连接或进程探测失败。": "Cause: Windows network connection or process probe failed.",
    "处理：关闭游戏和本程序后重新打开；仍失败时检查安全软件拦截，并尝试以管理员身份运行。":
        "Fix: close the game and this app and reopen; if it still fails, check whether security software is blocking, and try running as administrator.",
    "原因：nte-core 中已经存在一个抓包任务。": "Cause: an existing capture task is already running in nte-core.",
    "处理：先点击“停止同步”；若状态没有恢复，重启本程序后再同步。":
        "Fix: click “Stop sync” first; if the state does not recover, restart this app and sync again.",
    "原因：nte-core 的抓包会话已经停止。": "Cause: the nte-core capture session has stopped.",
    "处理：点击“启动背包同步”重新建立会话。": "Fix: click “Start sync” to re-establish the session.",
    "原因：本程序与 nte-core 的协议版本不一致。": "Cause: this app's and nte-core's protocol versions differ.",
    "处理：重新安装同一发布包中的完整程序，不要混用旧版 nte-core.exe。":
        "Fix: reinstall the full program from the same release package; do not mix with an old nte-core.exe.",
    "原因：本程序与 nte-core 的初始化握手未完成。": "Cause: the init handshake between this app and nte-core did not complete.",
    "处理：重启本程序；仍失败时重新安装完整发布包。":
        "Fix: restart this app; if it still fails, reinstall the full release package.",
    "原因：尚未捕获到完整背包数据。": "Cause: a complete backpack snapshot has not been captured yet.",
    "处理：请从游戏登录页启动同步后进入游戏，并等待背包数量稳定。":
        "Fix: start the sync from the game login page, then enter the game and wait for the backpack count to stabilize.",
    "原因：程序目录中缺少 nte-core.exe。": "Cause: nte-core.exe is missing from the program directory.",
    "处理：重新安装完整发布包，不要单独复制主程序运行。":
        "Fix: reinstall the full release package; do not run a copied standalone main program.",
    "原因：nte-core 在限定时间内没有响应。": "Cause: nte-core did not respond within the time limit.",
    "处理：重启本程序；仍失败时检查安全软件是否拦截 nte-core.exe。":
        "Fix: restart this app; if it still fails, check whether security software is blocking nte-core.exe.",
    "原因：nte-core.exe 无法启动或启动后异常退出。": "Cause: nte-core.exe cannot start or exits abnormally.",
    "处理：检查安全软件隔离记录与程序目录权限，然后重新安装完整发布包。":
        "Fix: check the security-software quarantine log and program-directory permissions, then reinstall the full release package.",
    "原因：稳定背包已收到，但无法写入当前账号数据库。":
        "Cause: the stable backpack was received but cannot be written to the current account database.",
    "处理：检查账号数据目录的写入权限和磁盘剩余空间；后台会自动重试。":
        "Fix: check write permissions for the account-data directory and free disk space; the background will retry automatically.",
    "原因：背包同步组件发生未分类错误。": "Cause: the sync component threw an unclassified error.",
    "处理：先停止并重新启动同步；仍失败时查看下方技术详情和日志，再反馈完整错误。":
        "Fix: stop and restart the sync first; if it still fails, view the technical details and logs below, then report the full error.",
    "原因：程序没有权限启动组件或写入账号数据。": "Cause: the program lacks permission to start a component or write account data.",
    "处理：检查程序和账号数据目录权限，并尝试以管理员身份运行。":
        "Fix: check the program and account-data permissions, and try running as administrator.",
    "原因：当前账号数据库正被另一个程序或本程序的残留进程占用。":
        "Cause: the current account database is held by another process or a leftover one from this app.",
    "处理：关闭其他 NTE Drive Calc 窗口，重启本程序后再同步。":
        "Fix: close other NTE Drive Calc windows, restart this app, then sync.",
    "原因：磁盘空间不足。": "Cause: insufficient disk space.", "处理：清理程序所在盘或账号数据所在盘后重新同步。":
        "Fix: free space on the program drive or the account-data drive, then resync.",
    "NTE Drive Calc 2.1 工作台": "NTE Drive Calc 2.1 Workbench", "未启动": "Not started",
    "背包同步": "Backpack sync",
    "请先关闭代理和加速器，停留在游戏登录页，再启动同步并进入游戏；稳定后仍会在后台监听后续变化。":
        "Turn off proxies and accelerators first, stay on the game login page, then start the sync and enter the game; once stable it keeps listening in the background.",
    "尚未启动 nte-core": "nte-core has not started", "环境配置": "Environment setup",
    "原始游戏 UID": "Original game UID", "计算配装": "Calculate loadout", "仓库管理": "Warehouse",
    " · 数据库仅保存该账号的稳定背包与方案": " · The database only stores this account's stable backpack and plans",
    "快照 #": "Snapshot #",
    "收到停止热键 {}；连续截图鉴定请使用完成热键 {} 返回。":
        "Received the stop hotkey {}; for continuous-screenshot identification use the completion hotkey {} to return.",
    "等待装备数据": "Waiting for equipment data", "开始连续截图鉴定": "Start continuous-screenshot identification",
    "截图鉴定": "Screenshot identification", "连续截图鉴定采集完成":
        "Continuous-screenshot identification capture complete", "正在匹配角色图纸并评分...":
        "Matching character blueprints and scoring…", "点击 OK 后请切回游戏。":
        "After clicking OK, switch back to the game.", "按 ": "By ",
    " 连续截图，按 ": " continuous screenshot, by ", " 完成并返回鉴定页。": " finish and return to the identification page.",
    "截图鉴定已启动：": "Screenshot identification started: ", " 截图，": " screenshot,",
    " 完成": " finish", "已完成鉴定截图 ": "Identification screenshots done ", " 张，点击开始鉴定继续。":
        " screenshot(s); click “Start identification” to continue.", "粘贴": "Paste",
    "剪贴板中没有图片、路径或文本数据。": "No image, path or text data in the clipboard.",
    "请先选择或粘贴图片路径。": "Please choose or paste an image path first.",
    "图片解析完成但未识别到装备": "Image parsed but no equipment identified",
    "未从图片中识别到可鉴定的驱动或卡带。": "No identifiable drive or tape found in the image.",
    "用户取消卡带主词条确认": "User cancelled the tape-main-stat confirmation", "已取消鉴定": "Identification cancelled",
    "鉴定截图成功: ": "Identification screenshot success: ", "鉴定截图失败": "Identification screenshot failed",
    "图片不存在。": "Image does not exist.", "手工鉴定输入无效": "Invalid manual-input identification",
    "鉴定截图失败: ": "Identification screenshot failed: ", "装备数据无效。": "Invalid equipment data.",
    "选择鉴定类型": "Choose an identification type", "自动识别": "Auto identify", "确认卡带主词条":
        "Confirm tape main stat", "请为每个识别到的卡带分别确认主词条；可直接输入中文或拼音搜索。":
        "Confirm the main stat for each identified tape separately; you can type Chinese or pinyin to search.",
    "装备类型": "Equipment type", "词条": "Stat", "紫": "Purple", "蓝": "Blue", "金": "Gold", "形状": "Shape",
    "开始单件鉴定": "Start single-item identification", "图片路径；多个图片可用分号分隔":
        "Image path; separate multiple images with semicolons", "选择图片": "Select image", "解析图片": "Parse image",
    "手动输入副词条名称；数值可省略。支持逗号、空格、换行混合分隔，例如：攻击力% 暴击，爆伤":
        "Type sub-stat names manually; values may be omitted. Comma, space and newline separators are supported, e.g. 攻击力% 暴击，爆伤",
    " 名角色可使用": " character(s) can use", "没有找到图纸可使用该装备的角色。":
        "No character blueprint uses this equipment.", " · 占比 ": " · share ",
    "清理鉴定临时图片失败，文件可能正被占用，已忽略: ":
        "Failed to clean up identification temp images; the file may be in use, ignored: ",
    "装备插件队列在 6 次串行退避后仍繁忙，本次请求未进入执行队列。":
        "The assembly-plugin queue is still busy after six serial back-offs; this request did not enter the execution queue.",
    "nte-core 的请求响应等待超时；这不是命名管道缺失的检测结果。":
        "The nte-core request response timed out; this is not a named-pipe-missing result.",
    "装配请求已经下发，但没有在等待时间内取得新的稳定背包快照。":
        "The assembly request was issued but no new stable backpack snapshot arrived within the wait.",
    "部分角色未极速装配": "Some characters were not quickly assembled", "正在准备极速装配…": "Preparing quick assembly…",
    "极速装配进度": "Quick-assembly progress", "切换自动装配": "Switch to auto-assembly", "极速装配": "Quick assembly",
    "选择装配方式": "Choose an assembly method", "极速装配：通过游戏内装备插件直接写入方案，速度快，无需打开配装页。":
        "Quick assembly writes the plan directly via the in-game assembly plugin; fast, no need to open the loadout page.",
    "自动装配：模拟游戏内操作逐步完成，无需装备插件，但需停在角色详情页且耗时更长。":
        "Auto-assembly simulates in-game operations step by step, no assembly plugin needed, but requires stopping on the character detail page and takes longer.",
    "自动装配": "Auto assembly", "当前探测确认装备插件命名管道不存在。通常表示 DLL/脚本未完成加载、Viewport Tick 未运行，或 IPC 版本不匹配。":
        "The probe confirms the assembly-plugin named pipe does not exist. This usually means the DLL/script has not finished loading, the Viewport Tick is not running, or the IPC versions mismatch.",
    "当前探测确认命名管道存在，但连接实例仍被占用。":
        "The probe confirms the named pipe exists, but its connection instance is still in use.",
    "当前探测确认命名管道存在；此前请求更可能是管道短暂不可用或等待响应超时，不是持续性的管道缺失。":
        "The probe confirms the named pipe exists; the earlier request was more likely a transient pipe-unavailable or response-timeout issue, not a persistent pipe-missing one.",
    "当前探测确认命名管道访问被拒绝，请检查程序与游戏的权限级别。":
        "The probe confirms the named pipe access was denied; check the permission level of the program and the game.",
    "装备插件通道不可用，当前管道探测结果：": "The assembly-plugin channel is unavailable; current pipe-probe result: ",
    "装备插件已收到请求但拒绝执行。": "The assembly-plugin received the request but refused to execute it.",
    "装配请求已经下发，但背包同步复核失败。": "The assembly request was issued but the sync recheck failed.",
    "背包同步服务尚未启动，请先在首页启动后台同步": "The sync service has not started; start the background sync on the home page first",
    "极速装配缺少当前账号数据库依赖": "Quick assembly is missing the current-account database dependency",
    "角色实例缓存均未包含": "Neither character-instance cache contains", "当前稳定背包快照未包含":
        "The current stable snapshot does not contain", "以下角色尚未获取到可用的角色实例 UID，未执行极速装配。":
        "The following characters have no usable character-instance UID yet, so quick assembly was skipped.",
    "以下角色存在无法安全确定的角色实例 UID，未执行极速装配。":
        "The following characters have character-instance UIDs that cannot be safely determined, so quick assembly was skipped.",
    "请保持游戏在线后重新启动背包同步，等待新的稳定快照，再重试未完成角色。":
        "Stay online in the game, restart the sync, wait for a new stable snapshot, then retry the unfinished characters.",
    "若多次同步仍无法获取这些角色的实例 UID，建议改用自动装配；也可以在游戏内手动完成这些角色的配装。":
        "If repeated syncs still cannot get these characters' instance UIDs, switch to auto-assembly; you can also outfit them in-game manually.",
    "正在装配": "Assembling", "已有装配任务正在执行，请等待指令下发完成。":
        "An assembly task is already running; wait for the instructions to finish.",
    "任务 #": "Task #", " 已保存日志。": " log saved.", "极速装配可能会有装配遗漏，建议自行检查一遍，并对遗漏角色单独进行极速装配补足。":
        "Quick assembly may miss some; we recommend checking yourself and doing a quick assembly for any missed character.",
    "装配完成": "Assembly complete", "装配失败": "Assembly failed", "是否改用逐步自动装配？":
        "Switch to step-by-step auto-assembly?",
    "当前已保存方案来自视觉扫描快照，装备 UID 是视觉扫描生成的临时标识；极速装配只能写入抓包同步（nte_core）提供的游戏原生 UID。":
        "The current saved plan comes from a vision-scan snapshot; its equipment UID is a temporary id generated by the scan. Quick assembly can only write the game's native UID provided by the capture sync (nte-core).",
    "为避免写入错误装备，可以改用逐步自动装配。若要使用极速装配，请完成一次背包同步，再重新计算并保存该角色的方案。":
        "To avoid writing the wrong equipment, switch to step-by-step auto-assembly. To use quick assembly, complete one sync, then recompute and save this character's plan.",
    "将通过游戏内装备插件把 [": "Will use the in-game assembly plugin to install [",
    "] 的已保存方案直接装入游戏。": "]'s saved plan directly into the game.",
    "若当前已经是目标配装会立即完成，否则发送指令并等待稳定背包快照确认；不需要切换到游戏配装页面。是否继续？":
        "If the current loadout already matches the target it finishes immediately; otherwise an instruction is sent and we wait for a stable snapshot to confirm; you do not need to switch to the game loadout page. Proceed?",
    "将依次向本地组件发送 ": "Will send assembly instructions to the local component in turn ",
    " 个角色的装配指令，已经正确装配的角色会直接跳过，其余角色在稳定背包快照确认后再处理下一个。":
        " character(s) at a time; correctly-assembled characters are skipped, and the next is handled once a stable snapshot confirms.",
    "是否继续？": "Proceed?", "为 [": "For [", "] 选择装配方式": "] choose an assembly method",
    "已先完成 ": "First completed ", " 个可获取角色实例的极速装配。": " character(s) whose instance could be fetched.",
    "极速装配未开始": "Quick assembly not started", "装配暂停": "Assembly paused", "装配复核未完成":
        "Assembly recheck incomplete", "本地组件未能完成装配。": "The local component failed to complete the assembly.",
    "请确认游戏已登录、插件已加载，且首页背包同步处于“后台监听”。":
        "Confirm the game is logged in, the plugin is loaded, and the home-page sync is on “Background listening”.",
    "为避免写入错误装备，可以改用逐步自动装配。若要使用极速装配，请完成一次背包同步，再重新计算并保存方案。":
        "To avoid writing the wrong equipment, switch to step-by-step auto-assembly. To use quick assembly, complete one sync, then recompute and save the plan.",
    "当前没有来自官方背包快照的已保存方案。请先重新计算并保存。":
        "There is no saved plan from an official stable snapshot. Recompute and save first.",
    "正在极速装配…": "Quick-assembling…", "没有向游戏发送任何装配指令。以下已保存方案不能用于极速装配。":
        "No assembly instruction was sent to the game. The following saved plans cannot be used for quick assembly.",
    "请重新计算并保存完整方案后再试。": "Recompute and save a complete plan, then try again.", "装备插件不可用":
        "Assembly plugin unavailable", " 在 [": " at [", "] 停止。": "] stopped.",
    "此前已确认 ": "Confirmed ", " 个角色；任务日志已保存。是否重试失败角色并继续？":
        " character(s) this time; the task log is saved. Retry the failed characters and continue?",
    " 次装配后的复核未完成。": " recheck incomplete after ",
    "由于没有取得可靠的新快照，本次没有继续发送后续装配请求。":
        "No reliable new snapshot was obtained, so no further assembly requests were sent this time.",
    "无法读取已保存方案。": "Cannot read the saved plan.", "无法读取官方 SQLite 方案。":
        "Cannot read the official SQLite plan.", "请先确认：": "Please confirm:",
    "1. 已在“设置 → 环境配置”重新部署与当前 nte-core 匹配的 nte-mods-plugin 和 equipment.nte。":
        "1. Redeploy, in Settings → Environment setup, the nte-mods-plugin and equipment.nte that match this nte-core.",
    "2. 游戏保持登录，随后从首页重新启动背包同步并等待“后台监听”。":
        "2. Keep the game logged in, then restart the sync from the home page and wait for “Background listening”.",
    "3. 完成上述检查后，点击右上角“极速装配”重新执行。":
        "3. After checking the above, click “Quick assembly” at the top-right to re-run.",
    "此前已确认 ": "Confirmed ", " 个角色；任务日志已保存。此次不会立即重试。":
        " character(s) this time; the task log is saved. It will not retry immediately.",
    "以下角色尚未保存当前方案。": "The following characters have not saved the current plan.", "未知角色": "Unknown character",
    "方案不可用": "Plan unavailable", "未完成": "Unfinished", "已装配 ": "Assembled ", " 个角色，执行 ":
        " character(s), executed ", " 个动作。": " actions.", "请检查角色识别结果后重新执行。":
        "Check the character-identification result, then re-run.", "预计装配 ": "Expected to assemble ",
    " 个角色，还有 ": " character(s), ", " 个未完成。": " remaining.", "未找到角色。": "Character not found.",
    "跳过角色。": "Skipped character.", "重复识别角色槽位。": "Repeated character-slot identification.",
    "未识别角色槽位。": "Character slot unidentified.", "未读取到文字": "Text not read",
    "图纸截图校验失败。": "Blueprint screenshot verification failed.", " 个角色。": " character(s).",
    "原因：这些驱动在游戏筛选器中的形状、品质和词条条件相同，自动装配无法唯一定位目标，可能装错同类驱动或留下空位。":
        "Cause: these drives share the same shape, grade and stat conditions in the game filter, so auto-assembly cannot uniquely locate the target; it may install the wrong same-type drive or leave empty slots.",
    "处理：请在游戏内手动补装上述驱动；也可先让重复驱动的等级、锁定或弃置状态不同后再重试。":
        "Fix: install the drives above manually in-game; or make the repeated drives' grade, lock or discard state different, then retry.",
    "请检查游戏画面是否稳定、图纸位置是否正确后重新执行。":
        "Check that the game screen is stable and the blueprint position is correct, then re-run.", " 个角色": " character(s)",
    "未知位置": "Unknown location", "（同条件驱动共 ": " (same-condition drives total ",
    "：重复驱动块 #": " · repeated drive block #", " 未能确认装入。": " failed to confirm installation.",
    "：驱动块 #": " · drive block #", " 未通过截图校验。": " failed the screenshot verification.",
    "未取得游戏截图，无法确认图纸结果。": "No game screenshot captured; the blueprint result cannot be confirmed.",
    "其余未识别槽位不属于本次目标角色，不影响本次装配结果。":
        "The other unidentified slots do not belong to this round's target characters and do not affect the assembly result.",
    " 页第 ": " page ", "主角名称": "Protagonist name", "游戏内主角名字": "In-game protagonist name",
    "记住此名字，不再提醒": "Remember this name and don't remind again", "自动装配准备": "Auto-assembly prep",
    "自动装配提示": "Auto-assembly note", "自动装配无法完美处理重复驱动情况。":
        "Auto-assembly cannot perfectly handle repeated drives.", "运行结束后，请自行填补因重复驱动产生的空缺。":
        "After it ends, fill in the gaps left by repeated drives yourself.", "零在游戏内显示为玩家名字，请输入该名字后继续自动装配。":
        "Zero displays in-game as the player name; enter that name to continue auto-assembly.",
    "需要输入主角在游戏中显示的名字。": "The in-game protagonist name must be entered.",
    "已有自动装配任务正在执行，请等待它结束。": "An auto-assembly task is already running; wait for it to finish.",
    "全局停止键": "Global stop key", "将模拟游戏内操作逐步装配。请在 3 秒内切换到游戏的角色详情页，并保持游戏窗口可见；执行期间可按设置中的全局停止键（":
        "It will simulate in-game operations to assemble step by step. Switch to the game's character detail page within 3 seconds and keep the game window visible; you can stop during execution with the global stop key (",
    "）停止。": ") stop.", "请保证游戏里的 C 键角色页面已打开，且游戏分辨率为 1080p 或 2K。":
        "Make sure the game's C-key character page is open and the game resolution is 1080p or 2K.",
    "当前全局停止键正由其他任务使用，请先停止该任务后再开始自动装配。":
        "The global stop key is currently in use by another task; stop that task before starting auto-assembly.",
    "自动装配失败": "Auto-assembly failed", "将模拟游戏内操作，依次装配 ": "It will simulate in-game operations to assemble ",
    " 个角色。": " character(s) in turn.", "无需装备插件，但需切换到游戏角色详情页，耗时更长；执行期间可按设置中的全局停止键停止。是否继续？":
        "No assembly plugin is needed, but you must switch to the game character detail page, which takes longer; stop with the global stop key during execution. Proceed?",
    "装配控制器缺少当前账号数据库依赖": "The assembly controller is missing the current-account database dependency",
    "自动装配缺少角色模板或当前账号截图目录依赖": "Auto-assembly is missing a character template or the current-account screenshot directory dependency",
    "自动装配未能完成。": "Auto-assembly did not complete.", "将模拟游戏内操作逐步装配 [":
        "It will simulate in-game operations to assemble [", "]。": "]", "不需要装备插件，但需切换到游戏角色详情页，耗时更长；执行期间可按设置中的全局停止键停止。是否继续？":
        "No assembly plugin is needed, but you must switch to the game character detail page, which takes longer; stop with the global stop key during execution. Proceed?",
    "保存自动装配提示偏好失败。": "Failed to save the auto-assembly note preference.",
    "配装展示缺少公开的 equipment presentation 依赖": "Loadout display is missing the public EquipmentPresentation dependency",
    "配装展示缺少 AppContext 或显式路径依赖": "Loadout display is missing AppContext or an explicit path dependency",
    "本次保存与上一套方案没有装备变动。": "This save has no equipment change vs. the previous plan.", "清空配装": "Clear loadout",
    "确定要从当前配装页移除所有已保存方案吗。": "Remove all saved plans from the current loadout page?",
    "方案历史和任务记录会保留，但这些方案不再参与装配。":
        "Plan history and task records are kept, but these plans no longer participate in assembly.",
    "已清空所有未锁定角色配装": "All unlocked-character loadouts cleared", "删除角色配装": "Delete character loadout",
    "新增槽位": "Add slot", "删除槽位": "Delete slot", "导入游戏内方案": "Import in-game plans",
    "将导入 ": "Importing ", " 名角色的游戏内方案。对应角色的现有未锁定方案会被替换，是否继续？":
        " character(s)' in-game plans. The existing unlocked plan for that character will be replaced. Proceed?",
    "一键导入": "One-click import", "已导入 ": "Imported ", " 名角色的游戏内方案。": " character(s)' in-game plans.",
    "当前没有已保存的配装。": "No loadout is saved yet.", "确定要从当前配装页移除 [":
        "Remove [", "] 的已保存方案吗。": "] from the current loadout page?",
    "方案历史会保留，但该方案不再参与装配。": "Plan history is kept, but this plan no longer participates in assembly.",
    "已删除角色配装。": "Character loadout deleted.", "主力": "Main", " · 配装槽位管理": " · Loadout-slot management",
    "管理槽位。": "Manage slots.", "新增配装槽位": "Add loadout slot", "槽位名称。": "Slot name.", "重命名配装槽位":
        "Rename loadout slot", "删除配装槽位": "Delete loadout slot", "配装锁定已": "Loadout lock ",
    "当前展示已失效，请刷新后重试。": "The current display has expired; refresh and try again.",
    "已导入游戏内配装 role=": "In-game loadout imported, role=", "] 已导入为计算器配装方案。":
        "] imported as the calculator loadout plan.", "当前没有待导入的完整游戏内方案。":
        "There is no complete in-game plan ready to import.", "另有 ": "In addition ", " 名角色因现有方案已锁定而跳过。":
        " character(s) were skipped because their current plan is locked.",
    "已一键导入游戏内配装 count=": "In-game loadout imported with one click, count=",
    " 名角色因方案已锁定而跳过。": " character(s) skipped because their plan is locked.",
    "已清空未锁定方案。以下方案因计算锁定而保留。": "All unlocked plans cleared. The following plans are kept because of the compute lock.",
    "当前配装槽位已不存在，请刷新页面。": "The current loadout slot no longer exists; refresh the page.",
    "管理配装槽位": "Manage loadout slots", "没有可管理的配装槽位。": "There are no loadout slots to manage.",
    "至少保留一个配装槽位": "Keep at least one loadout slot", "] 后，该槽位当前方案不再参与展示和装配；历史记录保留。是否继续？":
        "] after which this slot's current plan no longer participates in display or assembly; history is kept. Proceed?",
    "配装锁定": "Loadout lock", "导入目标槽位": "Import target slot", "目标配装槽位已锁定，请先解除锁定。":
        "The target loadout slot is locked; unlock it first.", "将 [": "Will [", "] 的游戏内配装导入到。":
        "] import the in-game loadout to.", "导入游戏内配装失败 role=": "In-game loadout import failed, role=",
    "一键导入游戏内配装失败。": "One-click in-game loadout import failed.", "未命名槽位": "Unnamed slot",
    "（槽位 #": "(slot #", "游戏配装加载计算配装对比数据失败，本次仅展示游戏配装":
        "Failed to load the loadout-comparison data for the in-game loadout; only the in-game loadout is shown this time",
    "游戏配装": "In-game loadout", "搜索角色名称（支持拼音）...": "Search character names (pinyin supported)...",
    "导入全部完整且未锁定的游戏内方案": "Import all complete, unlocked in-game plans",
    "通过游戏内装备插件直接写入已保存方案": "Write saved plans directly via the in-game assembly plugin",
    "模拟游戏内操作，逐步完成已保存方案": "Simulate in-game operations to complete saved plans step by step",
    "暂无已保存的配装。请先执行分配并保存。": "No loadout is saved yet; run an allocation and save first.",
    "读取已保存配装失败": "Failed to read the saved loadout", "已保存方案兼容性错误":
        "Saved-plan compatibility error", "读取游戏内装备失败": "Failed to read in-game equipment",
    "读取游戏内装备失败。": "Failed to read in-game equipment.", "正在读取最近一次 nte-core 游戏装备…":
        "Reading the most recent nte-core game equipment…", "刷新 SQLite 配装展示失败。":
        "Failed to refresh the SQLite loadout display.", "无法按当前官方静态数据解释部分已保存方案。方案未被修改；请查看日志中的形状、套装或属性 ID 后再决定是否重新计算。":
        "Some saved plans cannot be explained by the current published static data. The plans were not modified; check the shape, set or attribute ID in the logs before deciding whether to recompute.",
    "详细原因。": "Detailed cause.", "游戏内方案投影结果无效": "The in-game plan projection is invalid",
    "当前游戏快照中没有已装备驱动或卡带。": "The current game snapshot has no equipped drive or tape.",
    "刷新游戏内配装展示失败。": "Failed to refresh the in-game loadout display.",
    "当前游戏快照中没有可展示的角色装备。": "The current game snapshot has no character equipment to display.",
    "导入全部 ": "Import all ", " 套完整且未锁定的游戏内方案": " complete, unlocked in-game plans",
    "正在读取游戏内装备…": "Reading in-game equipment…", "正在读取已保存的配装…": "Reading the saved loadout…",
    "游戏配装评分投影失败。": "In-game loadout score projection failed.", "配装毕业率计算失败 role=":
        "Loadout completion-rate calculation failed, role=", "评分": "Score", "暂无特殊状态": "No special status",
    "没有匹配的游戏内角色。": "No matching in-game character.", "没有匹配的已配装角色。":
        "No matching equipped character.", "状态。": "Status.", "计算配装已锁定": "Calculate loadout locked",
    "与上一套计算配装存在变动": "Changes vs. the previous calculation loadout",
    "管理该角色的配装槽位": "Manage this character's loadout slots", "对应计算配装已锁定":
        "The corresponding calculation loadout is locked", "当前游戏配装已导入": "The current in-game loadout is imported",
    "（需先解除计算配装锁定）": "(unlock the calculation loadout first)", "可导入为计算配装":
        "Importable as the calculation loadout", "游戏配装不完整": "In-game loadout incomplete",
    " 的装备 UID (": "'s equipment UID (", ") 不在来源快照 ": ") is not in the source snapshot ",
    " 中": "]", "已保存方案兼容性错误：{}": "Saved-plan compatibility error: {}",
    " 的来源快照包含当前静态数据未定义的属性 ID。": "'s source snapshot contains an attribute ID not defined by the current static data.",
    " 的驱动形状 ": "'s drive shape ", " 不在当前静态数据中": " is not in the current static data", "空空幕": "Empty hollow",
    " 的核心套装 ": "'s core set ", "自建角色仅按当前词条与卡带主属性权重评分排序":
        "Custom characters are scored and sorted only by the current stat and tape-main-stat weights",
    "当前装备已变化，请刷新配装页面后重试。": "The current equipment has changed; refresh the loadout page and try again.",
    "替换优化": "Replace & optimize", "当前方案已锁定，请先在配装页解除锁定。":
        "The current plan is locked; unlock it on the loadout page first.", "优化替换 - ": "Optimize replace - ",
    "替换": "Replace", "优化替换": "Optimize replacement", "当前快照中没有可替换的同类装备。":
        "No same-category equipment can be replaced in the current snapshot.", "装配角色。": "Assembly character.",
    "候选按当前词条配装权重排序。": "Candidates are sorted by the current stat-loadout weights.",
    "；仅显示同": " ; only show same", " 的候选装备，不会占用本方案其他已选装备。":
        "] candidate equipment; it does not occupy the other selected equipment in this plan.", "当前驱动": "Current drive",
    "可替换": "Replaceable", "个)": " pieces)", "未找到该角色的已保存方案":
        "No saved plan found for this character", "锁定方案不能进行替换优化；请先解除锁定":
        "Locked plans cannot be replaced & optimized; unlock it first", "当前装备不在该方案绑定的背包快照中":
        "The current equipment is not in the snapshot bound to this plan", "当前方案无法在官方角色详情中定位，请重新计算并保存后重试。":
        "The current plan cannot be located in the official character detail; recompute and save, then retry.",
    "当前直伤收益。": "Current direct-damage gain.", "%（候选按直伤收益排序）": "% (candidates sorted by direct-damage gain)",
    "当前": "Current", "已保存为新的配装方案。": "Saved as the new loadout plan.", "直伤收益。": "Direct-damage gain.",
    "使用者。": "User.", "替换失败": "Replace failed", "无法读取官方角色详情。": "Cannot read the official character detail.",
    "优化方案。": "Optimized plan.", "未知属性": "Unknown attribute", "未知形状": "Unknown shape",
    "解除配装锁定": "Unlock loadout", "锁定配装": "Lock loadout",
    "当前方案已锁定：其装备不会进入其他角色的计算或替换候选":
        "The current plan is locked; its equipment will not enter other characters' compute or replace candidates",
    "当前方案未锁定：点击后保留本方案及其装备": "The current plan is not locked; clicking keeps this plan and its equipment",
    "变动": "Change", "装配": "Assemble", "此配装槽位为空；在计算保存时选择它即可写入方案。":
        "This loadout slot is empty; choose it when saving a calculation to write the plan.", "已导入": "Imported",
    "现有计算器方案已锁定，请先解除锁定": "The existing calculator plan is locked; unlock it first",
    "对比槽位。": "Compare slot.", "选择用于属性汇总的计算配装槽位": "Choose the calculation loadout slot used for the attribute summary",
    "卡带。": "Tape.", "角色优先": "Character priority", "全局最优": "Global optimum", "增量更新": "Incremental update",
    "无对比方案": "No comparison plan", "驱动 (": "Drive (", " 个):": " pieces):", "当前方案不完整": "Current plan incomplete",
    "选择装配槽位": "Choose an assembly slot", "当前没有已保存的配装槽位方案。":
        "No loadout-slot plan is saved yet.", "请选择多槽位角色本次要装配的方案。":
        "Choose the plan to assemble for this multi-slot character this time.", "已下发 ": "Issued ",
    " 个角色的配装": " character(s)' loadout", "（已进行至第 ": "(up to round ", " 轮装配）": " assembly)",
    " 个驱动": " drives", " + 1 个核心": " + 1 core", "主角": "Protagonist", "绿色": "Green", "橙": "Orange",
    "绿": "Green", "当前库存来源无法读取或修改锁定、弃置状态":
        "The current inventory source cannot read or modify lock/discard state", "等级未知": "Grade unknown",
    "II型驱动": "Type II drive", "III型驱动": "Type III drive", "IV型驱动": "Type IV drive", "未知装备": "Unknown equipment",
    "未知仓库状态。": "Unknown warehouse state.", "暂无词条数据": "No stat data yet", "锁定": "Lock", "弃置": "Discard",
    "按管理规则一键同步弃置/锁定状态": "Sync discard/lock state with one click following the management rules",
    "将手动修改的弃置/锁定状态写入游戏": "Write the manually-modified discard/lock state to the game",
    "搜索装备、套装、词条或已装备角色名…": "Search by equipment, set, stat or equipped-character name…",
    "仓库将在打开此页面时读取最新稳定背包快照。": "The warehouse reads the latest stable backpack snapshot when this page opens.",
    "正在读取背包稳定快照…": "Reading the stable backpack snapshot…", "读取失败": "Read failed",
    "正在检查手动修改…": "Checking manual modifications…", "将保存 ": "Will save ", " 件装备的手动状态：弃置 ":
        " piece(s) of equipment's manual state: discard ", " 件，锁定 ": " pieces, lock ", " 件，恢复正常 ":
        " pieces, restored.", "确认会通过本地核心组件直接写入游戏。":
        "Confirming will write directly to the game via the local core component.",
    "正在保存弃置/锁定状态到游戏…": "Saving discard/lock state to the game…", "正在计算弃置/锁定目标…":
        "Computing discard/lock targets…", "将按快照 #": "Will act on snapshot #", " 操作 ": " ", " 件装备。": " piece(s).",
    "弃置 ": "Discard ", " 件，取消状态 ": " pieces, cancel state ", "正在通过本地核心组件同步弃置/锁定状态…":
        "Syncing discard/lock state via the local core component…", "已完成弃置/锁定操作：弃置 ":
        "Discard/lock operation complete: discarded ", " 件，取消弃置 ": " pieces, un-discard ", " 件，取消锁定 ":
        " pieces, unlock ", " 件。": " pieces.", "检测到库存减少；如游戏内未分解库存，请重新在游戏登录页面背包同步。":
        "Inventory count decreased; if the equipment was not disassembled in-game, re-sync on the game login page.",
    "修改已提交，当前页面暂按核心组件接受结果显示；收到后续稳定快照时将自动刷新。":
        "The change was submitted; the current page shows the result accepted by the core component, and will refresh automatically when a subsequent stable snapshot arrives.",
    "当前为全量扫描库存：等级、锁定/弃置状态和已装备角色无法识别；鉴定与对比仍可使用。":
        "The current inventory is a full-scan inventory: grade, lock/discard state and equipped characters cannot be identified; identification and comparison still work.",
    "仓库读取失败。": "Warehouse read failed.", "读取仓库稳定快照失败。": "Failed to read the warehouse stable snapshot.",
    "显示 ": "Show ", "当前筛选条件下没有装备。请先完成背包同步，或调整筛选条件。":
        "No equipment under the current filter. Complete the sync first, or adjust the filter.",
    "游戏背包已有新快照；当前修改完成后仓库将自动刷新。":
        "The game backpack has a new snapshot; the warehouse will refresh automatically after the current change.",
    "仓库保存": "Warehouse save", "没有待保存的弃置/锁定状态修改。": "No discard/lock changes to save.",
    "仓库状态不可用": "Warehouse state unavailable", "全量扫描库存无法读取或修改锁定、弃置状态；请先获取背包同步快照。":
        "The full-scan inventory cannot read or modify lock/discard state; get the sync snapshot first.",
    "无法保存仓库状态": "Cannot save the warehouse state", "请先在工作台启动背包同步，并等待状态显示为稳定监听。":
        "Start the backpack sync on the workbench and wait for the state to show Stable listening.",
    "所有手动状态已与当前游戏背包一致。": "All manual states match the current game backpack.",
    "确认保存仓库状态": "Confirm saving the warehouse state", "仓库管理不可用": "Warehouse management unavailable",
    "管理配置无效": "Invalid management config", "无法管理仓库": "Cannot manage the warehouse",
    "当前稳定背包没有符合规则、需要变更状态的装备。":
        "The current stable backpack has no equipment that matches a rule and needs a state change.",
    "确认一键管理": "Confirm one-click management", "已通过游戏返回的新稳定快照 #":
        "Confirmed via the new stable snapshot # returned by the game, ", " 确认，仓库将自动刷新。":
        "; the warehouse will refresh automatically.", "仓库状态已确认": "Warehouse state confirmed",
    "筛选 (": "Filter (", "选中 ": "Selected ", "仓库弃置/锁定管理": "Warehouse discard/lock management",
    "取消弃置/锁定": "Cancel discard/lock", "修改指令已经提交，但尚未从游戏快照完整确认。":
        "The change command was submitted but not yet fully confirmed from the game snapshot.",
    "检测到库存减少": "Inventory count detected decreased", "仓库状态待确认": "Warehouse state pending confirmation",
    "等待后续背包快照确认。": "Waiting for subsequent backpack snapshot confirmation.", "0 项条件": "0 conditions",
    "关闭且不应用本次修改": "Close without applying this change", "副属性": "Sub-attribute",
    "至少符合的副属性词条数量": "The sub-attribute stat count must be met", "其他驱动形状": "Other drive shapes",
    " 项条件": " conditions", "装备鉴定结果": "Equipment identification result", "匹配角色评分": "Matching-character score",
    "装备鉴定对比": "Equipment identification comparison", "装备对比": "Equipment comparison",
    "请再选择另一件同类别装备进行对比。": "Choose another same-category equipment to compare.",
    "驱动和卡带不能互相对比；请选择同类别装备。": "Drives and tapes cannot be compared with each other; choose same-category equipment.",
    "左栏": "Left column", "右栏": "Right column", "装备鉴定失败": "Equipment identification failed",
    "已选择左栏 [": "Left column selected [", "]；请选择同类别装备作为右栏。":
        "] ; choose same-category equipment for the right column.", "装备对比失败": "Equipment comparison failed",
    "未能完成角色匹配评分。": "Could not complete the character-matching score.", "未能完成同类别装备鉴定对比。":
        "Could not complete the same-category equipment identification comparison.", "仓库状态修改进度":
        "Warehouse-state change progress", "仓库管理失败": "Warehouse management failed", "正在准备写入 ":
        "Preparing to write ", " 件装备状态…": " piece(s) of state…", "仓库状态管理失败。":
        "Warehouse-state management failed.", "未能完成一键弃置/锁定。":
        "Could not complete the one-click discard/lock.", "保存 (": "Save (", "点击卡片替换装备": "Click a card to replace equipment",
    "当前装配方案持有者。": "Current assembly-plan owner.", "角色页签顺序已保存": "Character-tab order saved",
    "处理角色页面未保存修改": "Handling unsaved changes on the character page", "加载角色索引": "Load character index",
    "加载角色详情": "Load character detail", "保存角色养成配置": "Save character-development config",
    "重置当前角色养成配置": "Reset current character-development config", "重置全部角色养成配置":
        "Reset all character-development config", "保存角色替换优化结果": "Save the character replace-optimization result",
    "边际收益（按每单位收益排序）": "Marginal gain (sorted by gain per unit)", "直伤毕业率 : --":
        "Direct-damage completion rate: --", "直伤评分 : --": "Direct-damage score: --",
    "使用当前官方角色指针和所选装备上下文计算。": "Computed with the current official character pointer and the selected equipment context.",
    "已有加成项目": "Existing bonus items", "直伤乘区明细": "Direct-damage multiplier detail", "直伤公式详情":
        "Direct-damage formula detail", "计算上下文。": "Calculation context.", " ｜ 技能倍率统一按 100% ｜ 百分比内部按小数参与计算":
        " ｜ skill multiplier is unified at 100% ｜ percentages are treated as decimals internally", "来源": "Source",
    "项目": "Item", "数值": "Value", "结果": "Result", "组成": "Composition", "最终直伤 = ": "Final direct damage = ",
    "当前角色状态尚无可计算的官方直伤技能或装备上下文。":
        "The current character state has no computable official direct-damage skill or equipment context.", "参数": "Parameters",
    "当前值": "Current value", "1单位": "1 unit", "每单位提升": "Gain per unit",
    "。当前没有可解释的直伤输入。": ". There is no explainable direct-damage input.", "直伤毕业率 : ":
        "Direct-damage completion rate: ", "直伤评分 : ": "Direct-damage score: ", "空幕加成": "Hollow bonus",
    "直伤收益: --": "Direct-damage gain: --", "卡带 / 驱动详情 (": "Tape / drive detail (", " 件)": " pieces)",
    "目标词条": "Target stat", "已装配驱动。": "Equipped drive.", "    空幕。": "    Hollow.", "汇总属性（实时计算）":
        "Summary attributes (real-time computation)", "官方推荐主属性。": "Officially recommended main attribute.",
    "官方方案未提供卡带或驱动。": "The official plan provides no tape or drive.", "暂无卡带或驱动。": "No tape or drive yet.",
    "已保存配装方案选择器": "Saved-loadout-plan selector", "中": "In", "直伤收益。": "Direct-damage gain.",
    "（暂无驱动/空幕，请先同步背包或保存配装方案）": "(no drive/hollow yet; sync the backpack or save a loadout plan first)",
    "未提供": "Not provided", "已装配": "Equipped", "未装配": "Not equipped", "基础加成": "Base bonus",
    "等级。": "Grade.", "觉醒等级": "Awakening level", "直伤技能": "Direct-damage skill", "技能等级": "Skill level",
    "角色等级与突破在主页面左侧选择；其余技能等级会继续保留在账号数据库中。":
        "Character level and breakthrough are chosen on the left of the main page; other skill levels are kept in the account database.",
    "设置觉醒和直伤技能": "Set awakening and direct-damage skill", "弧盘加成": "Arc-plate bonus",
    "未装备弧盘": "No arc plate equipped", "基础加成。": "Base bonus.", "技能描述。": "Skill description.",
    " - 养成指针": " - Development pointer", "名称。": "Name.", "（专属）": "(exclusive)", "（常驻同类型）":
        "(always-on same type)", "精炼。": "Refinement.", "暂无官方精炼说明。": "No official refinement notes yet.",
    "重置当前角色": "Reset current character", "将当前角色的等级、觉醒、技能和弧盘恢复为公共模板。":
        "Reset this character's level, awakening, skill and arc plate to the public template.",
    "额外形状与账号基础权重不会重置，是否继续？": "Extra shapes and account base weights will not reset; proceed?", "已重置": "Reset",
    "当前角色与弧盘已恢复为公共模板。": "The current character and arc plate are restored to the public template.",
    "重置全部角色": "Reset all characters", "将当前账号所有角色的等级、觉醒、技能和弧盘恢复为公共模板。":
        "Reset every character in this account's level, awakening, skill and arc plate to the public template.",
    "额外形状与账号基础权重不会重置，是否继续？": "Extra shapes and account base weights will not reset; proceed?",
    "将当前角色和弧盘恢复为公共模板；保留额外形状与基础权重":
        "Restore the current character and arc plate to the public template; keep the extra shape and base weight",
    "将本账号所有角色和弧盘恢复为公共模板；保留额外形状与基础权重":
        "Restore all this account's characters and arc plates to the public template; keep the extra shape and base weight",
    "角色图纸": "Character blueprint", "查看角色套装形状与可用图纸方案":
        "View the character's set shape and available blueprint plans", "基础权重": "Base weight",
    "编辑当前账号角色基础权重，以及全部账号共享的额外形状覆盖":
        "Edit this account's character base weight, plus the extra-shape override shared by all accounts",
    "未保存角色状态": "Unsaved character state", "角色养成指针有未保存修改，是否先保存？":
        "The character-development pointer has unsaved changes; save them first?",
    "角色养成指针已保存到当前账号数据库。": "The character-development pointer is saved to the account database.",
    " 个角色与弧盘恢复为公共模板。": " character(s) and arc plates restored to the public template.",
    "当前没有需要保存的角色修改。": "No character changes need saving.", "暂无官方角色数据。": "No official character data yet.",
    "角色等级不在官方成长数据范围内": "The character level is outside the official growth-data range",
    "保存角色顺序失败": "Failed to save the character order", "词条权重（只读）": "Stat weights (read-only)",
    "直伤公式词条按当前边际收益归一化；未参与直伤公式的词条保留基础权重":
        "Direct-damage-formula stats are normalized by current marginal gain; stats not in the formula keep their base weight",
    "当前面板权重。": "Current panel weights.", "直伤权重": "Direct-damage weight", "最终权重": "Final weight",
    "不再自动显示": "No longer shown automatically", "未找到教程图片，请检查 config/templates/guide。":
        "Tutorial image not found; check config/templates/guide.", "保存新手引导已读状态失败，下次可能会再次显示。":
        "Failed to save the tutorial-read state; it may show again next time.", "异能伤害%": "Attribute-damage%",
    "元素": "Element", "伤害%": "Damage%", "不支持的装备类别。": "Unsupported equipment category.",
    "过滤设置：品质 ": "Filter settings: grade ", " ；类型 ": " , type ", "保存过滤设置失败": "Failed to save filter settings",
    "过滤设置无效": "Invalid filter settings", "账号分配过滤设置无效，已使用默认值。":
        "Invalid account allocation filter settings; using defaults.", "由于增量逻辑设定，需要保留一张 raw_drive_0001.png，请勿删除。":
        "Due to the incremental logic, one raw_drive_0001.png must be kept; do not delete it.",
    "将删除 ": "Will delete ", " 个其它扫描截图、": " other scan screenshot(s), ",
    " 个临时鉴定粘贴截图，不可恢复。": " temporary identification-paste screenshot(s); cannot be undone.",
    "注意：丢失用于对比的截图，请重新全量扫描，或不要使用全自动增量扫描。":
        "Note: if the comparison screenshots are lost, rescan fully or avoid using fully-auto incremental scan.",
    "全自动增量首图插队：旧 raw_drive_0001 已移动到 ":
        "Fully-auto incremental first-image queuing: the old raw_drive_0001 was moved to ",
    "增量首图 OCR 数据比对。": "Incremental first-image OCR comparison.", "增量扫描基准图不可读取，请重新全量扫描。":
        "The incremental-scan base image cannot be read; rescan fully.", "增量首图与 raw_drive_0001 一致，解析完成后删除 ":
        "The incremental first image matches raw_drive_0001; after the parse completes, delete ",
    "删除截图文件失败。": "Failed to delete the screenshot file.", "增量首图 OCR 数据比对失败，将保留 probe 进入正常解析。":
        "The incremental first-image OCR comparison failed; the probe will be kept for normal parsing.",
    "不一致": "Inconsistent", "移动失败截图失败。": "Move failed, screenshot failed.", "删除重复截图失败。":
        "Failed to delete the duplicate screenshot.", "增量截图重命名失败。": "Failed to rename the incremental screenshot.",
    "需要重新全量扫描": "A full rescan is needed", "由于版本更新解析逻辑变动，需要重新进行全量扫描":
        "The parse logic changed with the version update; a full rescan is needed",
    "收到停止热键 {}，准备停止当前扫描/状态同步任务。":
        "Received the stop hotkey {}; preparing to stop the current scan/state-sync task.",
    "收到停止热键 {}，但当前没有可停止的扫描器。":
        "Received the stop hotkey {}, but there is no scanner to stop right now.", "补录未识别词条": "Re-entry of unidentified stats",
    "缺失词条": "Missing stats", "打开截图": "Open screenshot",
    "以下装备已识别到 3 条有效副词条，请补录缺失的 1 条后入库。":
        "The equipment below has 3 valid sub-stats identified; add the missing 1 stat before it enters the inventory.",
    "补录入库": "Re-entry to inventory", "已识别。": "Identified.", "形状：": "Shape:", "打开截图失败": "Failed to open the screenshot",
    "补录未完成": "Re-entry incomplete", "请选择缺失词条。": "Please select the missing stat.", "补录重复": "Duplicate re-entry",
    " 已存在，请选择真正缺失的词条。": " already exists; select the truly missing stat.", "开始扫描或解析库存":
        "Start scanning or parsing inventory", "全量扫描管理": "Full-scan management", "所有角色": "All characters",
    "所选角色": "Selected character", "仅金品质": "Gold grade only", "仅金紫品质": "Gold and purple grades only",
    "仅驱动": "Drives only", "仅卡带": "Tapes only", "正常处理": "Normal handling", "任意一个": "Any one",
    "任意两个": "Any two", "任意三个": "Any three", "任意四个": "Any four", "未设置词条条件": "No stat condition set",
    " 等 ": " etc. ", " 项": " conditions", "港澳台服": "HK/Macau/Taiwan server",
    "开启后，扫描后弃置/锁定使用港澳台服的十字键左右直控方式。":
        "When on, post-scan discard/lock uses the HK/Macau/Taiwan server's D-pad left/right direct control.",
    "评分处理": "Score handling", "预留规则": "Reserved rule", "命中规则的装备将被保留或直接锁定":
        "Equipment matching a rule is kept or locked directly", "新增规则": "Add rule", "启用此规则": "Enable this rule",
    "直接锁定": "Lock directly", "仅保留": "Keep only", " 副本": " instance", "· 评分不高于设定等级时弃置":
        "· Discard when the score is not above the set grade", "· 不满足规则时取消弃置":
        "· Cancel discard when the rule is not met", "· 评分达到设定等级时锁定":
        "· Lock when the score reaches the set grade", "· 不满足规则时解除锁定":
        "· Unlock when the rule is not met", "· 角色范围：决定按哪些角色评分":
        "· Character range: decides which characters are scored", "· 品质、类别和类型：决定处理哪些装备":
        "· Grade, category and type: decide which equipment is processed", "· 选择跳过时，会保留装备当前状态":
        "· When skipping, the equipment keeps its current state", "选择": "Select", "角色范围": "Character range",
    "品质范围": "Grade range", "处理类别": "Processing category", "类型范围": "Type range", "遇到锁定": "Hit a lock",
    "遇到弃置": "Hit a discard", "，卡带 ": " · Tape ", "主：": "Main:", "副：": "Sub:", "必含。": "Required.",
    "开启中": "Enabling", "关闭中": "Disabling", "最高评分低于等于": "Highest score below or equal to",
    "最高评分高于等于": "Highest score above or equal to", "暂未添加预留规则": "No reserved rule added yet",
    "删除规则": "Delete rule", "确定删除这条预留规则。": "Delete this reserved rule?", "说明": "Notes", "配置无效":
        "Invalid config", "已选": "Selected", "名": " characters", "选择类型范围": "Choose the type range",
    "选择弃置/锁定评估角色": "Choose discard/lock evaluation characters",
    "这些角色只用于本次弃置/锁定评分，不会改变计算页面的角色选择或优先级。":
        "These characters are only used for this discard/lock scoring and do not change the character selection or priority on the calculate page.",
    "搜索角色（支持拼音）": "Search characters (pinyin supported)", "状态与扫描计划不一致，已跳过 ":
        "State and scan plan are inconsistent; skipped ", " 件且未执行操作。": " piece(s) without performing any action.",
    "例如：双爆输出卡带": "E.g. double-crit output tape", "规则名称": "Rule name", "装备对象": "Equipment target",
    "命中后处理": "On-match handling", "卡带主词条（命中任一）": "Tape main stat (match any)", "选择范围": "Select range",
    "副词条命中": "Sub-stat hit", "必须包含（可多选）": "Required (multi-select)", "不能少于命中数量。":
        "Must be at least the hit count.", "驱动规则至少选择一个副词条。":
        "Drive rules must select at least one sub-stat.", "卡带规则至少选择主词条或副词条。":
        "Tape rules must select at least one main or sub stat.", "必须包含的副词条必须同时在副词条命中池中。":
        "The required sub-stat must also be in the sub-stat hit pool.", "不能少于命中数量。": "Must be at least the hit count.",
    "必须包含的副词条数量必须少于命中数量。": "The count of required sub-stats must be less than the hit count.",
    "预留卡带": "Reserved tape", "预留驱动": "Reserved drive", "必须包含数量必须少于命中数量":
        "The required count must be less than the hit count", "已停止继续解析，本次已解析 ":
        "Stopped continuing the parse; parsed ", " 张截图。": " screenshot(s) this time.", "由于解析任务已取消，本次结果未写入/更新 SQLite 背包快照。":
        "The parse task was cancelled; this result was not written/updated to the SQLite inventory snapshot.",
    "VisionWorkerThread: 即将发射 processing_done 信号": "VisionWorkerThread: about to fire the processing_done signal",
    "截图文件夹为空，没有需要处理的图片。": "The screenshot folder is empty; nothing to process.",
    "VisionWorkerThread: 解析已取消": "VisionWorkerThread: parse cancelled", "找不到截图文件夹 ":
        "Screenshot folder not found ", "VisionWorker 异常。": "VisionWorker exception.", "VisionWorker 捕获 SystemExit。":
        "VisionWorker caught SystemExit.", "增量重复截图已过滤。": "Incremental duplicate screenshots filtered.",
    "解析待补录。": "Parse pending re-entry.", "解析失败。": "Parse failed.", "⏳  计算中...": "⏳  Calculating...",
    "视觉解析线程完成，准备启动分配计算...": "Vision parse thread finished; about to start the allocation computation...",
    "解析成功 ": "Parse succeeded ", " 张，解析失败 ": " screenshot(s), parse failed ",
    " 张，过滤重复 ": " screenshot(s), duplicate filtered ", "扫描解析完成": "Scan parse complete",
    "截图解析完成": "Screenshot parse complete", "截图解析失败": "Screenshot parse failed", "用户取消截图解析":
        "User cancelled the screenshot parse", "开始计算": "Start calculation", "解析已取消": "Parse cancelled",
    "已启用扫描后管理：扫描解析后会继续计算并同步弃置/锁定状态。":
        "Post-scan management enabled; calculations and discard/lock sync run after the parse.",
    "全量扫描准备": "Full-scan preparation", "鼠标": "Mouse", "手柄": "Gamepad", "扫描完成，正在解析截图...":
        "Scan complete; parsing screenshots...", "全量解析进度": "Full-parse progress", "全量视觉扫描失败":
        "Full vision scan failed", "扫描捕获失败": "Scan capture failed", "请先选择目标角色！":
        "Please select a target character first!", "仅生成库存数据": "Generate inventory data only",
    "当前未选择任何角色，本次扫描解析只会写入 SQLite 背包快照，不会进行配装计算。":
        "No character is selected; this scan parse will only write the SQLite inventory snapshot, not run a loadout calculation.",
    "词条自选不可用": "Stat self-selection unavailable", "正在解析 (": "Parsing (", "已写入视觉扫描库存快照 #":
        "Written to the vision-scan inventory snapshot #", "；没有抓包快照时可用于计算和自动装配。":
        " ; with no capture snapshot it can be used for calculation and auto-assembly.", "待补录 ": "Re-entry pending ",
    " 件，已补录 ": " piece(s), re-entered ", " 件并与本次识别结果共同写入 SQLite 快照。":
        " piece(s) together with this identification result into the SQLite snapshot.", "扫描后管理：参与计算 ":
        "Post-scan management: participates in calculation ", " 件，目标变更 ": " pieces, target changed ", " 个，已处理 ":
        " piece(s), processed ", " 个。": " piece(s).", "弃置 ": "Discard ", " 个，取消弃置 ": " piece(s), un-discard ",
    " 个；锁定 ": " piece(s); lock ", " 个，取消锁定 ": " piece(s), unlock", "截图解析出错。": "Screenshot parse error.",
    "⏳  扫描中... (": "⏳  Scanning... (", " 停止)": " stop)", "扫描/解析中... (": "Scanning/parsing... (",
    "全量扫描出错。": "Full-scan error.", "扫描完成但没有捕获新装备": "Scan complete with no new equipment captured",
    "未捕获到新装备，无需解析。": "No new equipment captured; nothing to parse.", "扫描出错。": "Scan error.",
    "全量扫描前请先填写库存数量。": "Please fill in the inventory count before the full scan.",
    "库存数量必须在 1-2000 之间。": "Inventory count must be between 1 and 2000.",
    "全部截图解析会读取文件夹根目录下所有截图，可能导致旧截图重复写入库存。":
        "Full-screenshot parse reads every screenshot in the folder root, which may re-record old screenshots.",
    "如若产生库存异常，请重新全量扫描。": "If inventory looks wrong, rescan fully.", "确定继续吗？": "Proceed?",
    "扫描后管理配置无效": "Invalid post-scan management config", "解析成功 0 张，解析失败 0 张，过滤重复 ":
        "Parse succeeded 0 screenshots, failed 0 screenshots, duplicate filtered ",
    "全量视觉扫描解析不完整": "Full vision-scan parse is incomplete", "扫描结果不完整": "Scan result is incomplete",
    "视觉库存快照写入失败": "Vision inventory snapshot write failed", "库存写入失败": "Inventory write failed",
    "失败截图已移动到 failed 文件夹 ": "Failed screenshots moved to the 'failed' folder: ",
    "增量截图已改名接入全量序列 ": "Incremental screenshots renamed to join the full-scan sequence: ",
    "本次未配置角色优先级，已仅生成/更新 SQLite 背包快照，未进行配装计算。":
        "No character priority configured; only the SQLite inventory snapshot was generated/updated, no loadout calculation.",
    "点击“确定”后程序会最小化并准备开始全量扫描。":
        "After clicking OK the app will minimize and prepare for the full scan.",
    "请切换至游戏的驱动仓库页面。": "Please switch to the game's driver warehouse page.",
    "扫描完成，正在解析 (": "Scan complete; parsing (", "扫描完成，正在等待解析进度... (":
        "Scan complete; waiting for parse progress... (", "用户取消扫描补录": "User cancelled scan re-entry",
    "补录已取消": "Re-entry cancelled", "本次全量视觉扫描未写入 SQLite 背包快照。":
        "This full vision scan did not write a SQLite inventory snapshot.", "扫描补录失败": "Scan re-entry failed",
    "补录失败": "Re-entry failed", "本次结果未切换 SQLite 当前库存快照。":
        "This result did not switch the SQLite current-inventory snapshot.", "视觉扫描 SQLite 快照写入失败。":
        "Vision-scan SQLite snapshot write failed.", "本次扫描未写入 SQLite 背包快照。":
        "This scan did not write a SQLite inventory snapshot.", "品质范围过滤 ": "Grade-range filter ",
    "处理类别过滤 ": "Processing-category filter ", "类型范围过滤 ": "Type-range filter ",
    "请把列表滚动到顶部；程序会在倒计时后按网格随机偏移点击并滚动遍历截图。":
        "Scroll the list to the top; after the countdown the app clicks with random grid offsets and scrolls through the screenshots.",
    "请确保选中第一排第一个驱动；程序会在倒计时后接管虚拟手柄遍历截图。":
        "Make sure the first drive in the first row is selected; after the countdown the app takes over the virtual gamepad to page through.",
    "补录待识别装备失败。": "Failed to re-entry the pending-to-identify equipment.",
    "流式同步会在背包内容连续数秒没有变化后写入 SQLite，并继续后台监听。原始诊断文件默认关闭。":
        "Streamed sync writes to SQLite after the backpack content is unchanged for several seconds, then keeps listening in the background. The raw diagnostic file is off by default.",
    "本地核心组件流式同步": "Local core component streamed sync", "手柄扫描": "Gamepad scan",
    "背包获取方式。": "Backpack acquisition method.", " 秒": " s", "内容稳定等待。": "Content-stability wait.",
    " 份": " copies", "始终保留当前快照和已保存装配方案引用的快照。":
        "Always keep the current snapshot and any snapshot referenced by saved assembly plans.",
    "历史快照保留。": "History-snapshot retention.", "特殊情况所需，请勿随意填写此空": "Only fill this in for special cases",
    "抓取网卡。": "Capture network card.", "软件启动后自动在后台等待背包": "After the software starts, it waits for the backpack in the background",
    "自动启动。": "Auto-start.", "保存原始抓包（.pcapng，排错时才开启）":
        "Save the raw capture (.pcapng; only enabled for troubleshooting)",
    "文件仅保存到当前账号的 logs/nte_core/raw_capture。停止同步后自动保留最近 5 份，并优先将历史文件压至 512 MiB；正在写入和最新的一份不会被删除。":
        "Files are saved only to the current account's logs/nte_core/raw_capture. After stopping the sync it keeps the 5 most recent copies and compresses historical files toward 512 MiB; the in-write and latest copy are not deleted.",
    "打开抓包目录": "Open the capture directory", "诊断抓包。": "Diagnostic capture.", "保存同步设置": "Save sync settings",
    "清理历史快照": "Clean history snapshots", "Npcap · 背包同步必需": "Npcap · required for sync",
    "Npcap 抓包用于识别背包；虽有一定风险，但低于视觉扫描快照，建议优先使用。":
        "Npcap capture identifies the backpack; it carries some risk, less than the vision-scan snapshot, so prefer it.",
    "下载 Npcap 1.88": "Download Npcap 1.88", "检测 Npcap 状态": "Check Npcap state", "诊断 nte-core": "Diagnose nte-core",
    "装备插件 · 极速装配必需": "Assembly plugin · required for quick assembly",
    "<b>简单原理：</b>极速装配会把 dwmapi.dll 放入游戏目录，由游戏加载后通过装备 Mod 脚本调用或 Hook 游戏内部功能，直接发送装备指令。<br><span style='color:#d29922'><b>风险提示：</b>该功能会介入游戏进程，但不会直接篡改游戏数据；仍可能触发游戏保护，产生兼容问题或账号风险。</span>":
        "<b>Simple principle:</b> Quick assembly puts dwmapi.dll into the game directory; the game loads it and calls or hooks internal functions via the assembly Mod script to send equipment commands directly.<br><span style='color:#d29922'><b>Risk notice:</b> This feature intervenes in the game process but does not directly modify game data; it may still trigger game protection and cause compatibility or account risks.</span>",
    "可手动粘贴 HTGame.exe 的完整文件地址": "You can paste the full file address of HTGame.exe manually",
    "选择 HTGame.exe": "Choose HTGame.exe", "自动检测": "Auto-detect", "游戏主程序。": "Game main program.",
    "我已阅读并理解上述风险，仍自愿使用装备插件并承担相应风险":
        "I have read and understood the risk notice above and still voluntarily use the assembly plugin and accept the associated risks.",
    "诊断 dwmapi": "Diagnose dwmapi", "部署装备插件": "Deploy assembly plugin", "还原游戏目录": "Restore the game directory",
    "启用运行日志": "Enable run logs", "零在游戏内显示的玩家名字": "The in-game player name for Zero", "快捷键绑定":
        "Hotkey bindings", "检查更新": "Check for updates", "填写 Mirror CDK（仅用于请求下载地址）":
        "Fill in the Mirror CDK (used only to request the download address)", "加入群聊": "Join the group chat",
    "无法读取静态数据库中的设置默认值。": "Cannot read the settings default value from the static database.",
    "当前页面宿主未启用 SQLite 同步设置": "The current page host has SQLite sync settings disabled",
    "当前页面宿主未启用 SQLite 快照维护": "The current page host has SQLite snapshot maintenance disabled",
    "实时日志输出。": "Live log output.", "云异环模式：正在开发中": "Cloud Heng mode: in development",
    "主角游戏名。": "Protagonist game name.", "全局截图按键。": "Global screenshot key.", "截图完成按键。":
        "Screenshot-completion key.", "紧急停止按键。": "Emergency-stop key.", "当前版本。": "Current version.",
    "当前截图。": "Current screenshot.", " 个 · ": " piece(s) · ", "清理所有截图": "Clear all screenshots",
    "打开文件夹": "Open folder", "清理": "Clean", "此版本没有填写更新说明。":
        "This version has no update notes filled in.", "发现更新": "Update found", "永不提醒": "Never remind again",
    "当前版本不再提醒": "No longer remind for the current version", "Mirror 酱响应不是对象。":
        "The Mirror response is not an object.", "Mirror 酱响应缺少 version_name。":
        "The Mirror response is missing version_name.", "Mirror 下载地址无效。": "Invalid Mirror download address.",
    "已取消更新下载安装包。": "Update installer download cancelled.", "发现新版本 ": "New version found ",
    "Mirror 酱错误码。": "Mirror error code.", "下载的安装程序为空或不完整。": "The downloaded installer is empty or incomplete.",
    "安装程序下载不完整，请重新下载。": "The installer download is incomplete; please re-download.",
    "Mirror 酱响应不是有效 JSON。": "The Mirror response is not valid JSON.", "Mirror 酱未返回可用更新信息。":
        "The Mirror returned no usable update information.", "下载内容不是有效的 Windows 安装程序。":
        "The downloaded content is not a valid Windows installer.", "全面均衡": "Balanced", "少角冲分": "Few-character score push",
    "倒带推荐": "Rewind recommendation", "根据培养角色、目标评分与当前库存，生成 8 个驱动形状的自定义抽取方案。":
        "Based on cultivated characters, target score and current inventory, generate a custom draw plan across the 8 drive shapes.",
    "使用": "Use", "进行倒带": "Run rewind", "增加 0.1%": "Increase 0.1%", "减少 0.1%": "Decrease 0.1%",
    "生成方案": "Generate plan", "正在加载角色列表…": "Loading the character list…", "角色列表加载失败":
        "Character list loading failed", "培养策略说明": "Cultivation-strategy notes",
    "· 全面均衡：优先补培养角色中没达到目标评分的驱动，并兼顾库存":
        "· Balanced: fill in drives for cultivated characters below the target score, and keep the inventory in mind",
    "· 少角冲分：只看冲分角色，优先补缺分更多的驱动":
        "· Few-character score push: only look at score-push characters, prefer drives that fill more of the gap",
    "自选评分等级说明": "Self-selected-grade notes", "D：0%": "D: 0%", "C：20%": "C: 20%", "B：30%": "B: 30%",
    "A：40%": "A: 40%", "S：50%": "S: 50%", "SS：60%": "SS: 60%", "SSS：70%": "SSS: 70%", "ACE：80%": "ACE: 80%",
    "自选：以填写百分比为准": "Self: based on the entered percentage",
    "请选择自选评分百分比（1.0%～100.0%）。": "Enter a self-selected score percentage (1.0%–100.0%).", "分析中…": "Analyzing…",
    "重新生成": "Regenerate", "生成推荐": "Generate recommendation", "未生成推荐": "No recommendation generated",
    "正在生成推荐": "Generating recommendation", "已打开倒带推荐，正在后台读取快照并匹配角色评分质量…":
        "The rewind recommendation is open; the background is reading snapshots and matching character-score quality…",
    "推荐结果": "Recommendation results", "推荐已生成；可继续手动调整八个槽位。":
        "The recommendation is generated; you can keep manually adjusting the eight slots.", "推荐方案": "Recommendation plan",
    "已选 ": "Selected ", " 名": " characters", "评分等级": "Score grade", "选择冲分角色": "Choose score-push characters",
    "选择角色": "Select characters", "选择意向培养角色": "Choose intended-cultivation characters",
    "选择希望培养的角色。倒带会优先覆盖这些角色所需卡带的驱动形状。":
        "Choose the characters you want to cultivate. Rewind will preferentially cover the drive shapes for these characters' tapes.",
    "可多选。少角冲分只分析这些角色低于目标等级的已装配驱动。":
        "Multi-select. Few-character score push only analyzes these characters' equipped drives below the target grade.",
    "未选择，请选择角色": "Not selected; choose characters", "推荐提示": "Recommendation note", "培养角色": "Cultivation character",
    "仅在全面均衡策略中生效": "Only effective under the balanced strategy", "冲分角色": "Score-push character",
    "仅在少角冲分策略中生效": "Only effective under the few-character score-push strategy",
    "全面均衡推荐已生成；可继续手动调整八个槽位。":
        "The balanced recommendation is generated; you can keep manually adjusting the eight slots.",
    "少角冲分推荐已生成；可继续手动调整八个槽位。":
        "The few-character score-push recommendation is generated; you can keep manually adjusting the eight slots.",
    "读取倒带分析数据失败。": "Failed to read the rewind analysis data.", "开始": "Start", "驱动定制说明":
        "Drive-customization notes", "· 否：使用随机驱动，十连固定消耗 600。":
        "· No: use random drives; the ten-pull fixed cost is 600.", "· 是且不做更改：沿用游戏内当前自定义候选。":
        "· Yes and no change: keep the current in-game custom candidates.", "· 是且应用方案：先把已保存的八槽推荐写入游戏，再按识别价格十连。":
        "· Yes and apply plan: first write the saved eight-slot recommendation to the game, then ten-pull by the identified price.",
    "初级难度没有驱动定制，蓝色品质单选时只能选择“否”。":
        "The easy difficulty has no drive customization; when only the blue grade is selected, only “No” can be chosen.",
    "添加驱动候选": "Add drive candidate", "使用前请提前打开游戏内的倒带页面。此功能仍处于实验性开发阶段，当前缺少实机测试条件，不保证可以使用。执行期间可按设置中的全局停止键（":
        "Open the in-game rewind page before use. This feature is still experimental and lacks device-test conditions, so it may not work. During execution you can stop it with the global stop key (",
    "）停止。": ") stop.", "抽取品质（可多选）": "Draw grade (multi-select)", "驱动定制": "Drive customization",
    "从 12 种驱动中选择，确认后填入当前候选槽：": "Choose from the 12 drive shapes; confirm to fill the current candidate slot:",
    "蓝色品质": "Blue grade", "紫色品质": "Purple grade", "金色品质": "Gold grade", "是且不做更改": "Yes and no change",
    "是且应用方案": "Yes and apply plan", " 型驱动": " drive", " 型驱动 · 库存 ": " drive · inventory ", "库存 ":
        "inventory ", "倒带中…": "Rewinding…", "重新进行倒带": "Re-run the rewind", "请先保存八槽方案":
        "Save the eight-slot plan first", "当前全局停止键正由其他任务使用，请先停止该任务后再进行倒带。":
        "The global stop key is currently in use by another task; stop that task before running the rewind.",
    "剩余 ": "Remaining ", "倒带完成 ": "Rewind complete ", " 次，": " times,", "剩": " left", "清空候选": "Clear candidates",
    "点击槽位可继续逐个调整形状。": "Click a slot to keep adjusting shapes one by one.",
    "当前页面候选已清空；已保存方案保持不变，重新打开后会再次载入。":
        "The current page's candidates are cleared; the saved plan is unchanged and reloads when you reopen it.",
    "已保存方案": "Saved plan", "已载入上次保存的八槽方案。": "The last-saved eight-slot plan is loaded.",
    "点击空槽，从 12 种驱动中逐个添加。": "Click an empty slot to add drives one by one from the 12 shapes.",
    "填满八槽后保存": "Fill all eight slots, then save", " 槽": " slots", "+": "+", "点击添加驱动": "Click to add a drive",
    "缺分 ": "Gap ", " · 库存 ": " · inventory ", " · 概率 ": " · probability ", "词条配装缺少 AppContext 依赖":
        "Stat-loadout is missing the AppContext dependency",
    "· 驱动副词条黑名单默认属于硬过滤，命中任一黑名单词条的驱动不参与配装；开启“黑名单为零权重”后不再硬过滤，黑名单词条在驱动 Top-K 评分中按 0 分计算":
        "· The drive sub-stat blacklist belongs to hard filter by default; drives matching any blacklisted stat are excluded. After enabling “blacklist → zero weight” they are no longer hard-filtered and count 0 in the drive Top-K score",
    "· 卡带不受副词条黑名单影响": "· Tapes are not affected by the sub-stat blacklist",
    "· 套装与卡带主词条属于硬过滤": "· Sets and tapes' main stats belong to the hard filter",
    "· 卡带/驱动副词条是优先级，不是硬过滤": "· Tape/drive sub-stats are a priority, not a hard filter",
    "· 顺序模式先使用连续前缀的最深候选池；组合无解时逐层放宽，最后回到完整候选池":
        "· Order mode uses the deepest candidate pool of the longest matching prefix first; on no solution, relax layer by layer back to the full pool",
    "· 优先级一致时，优先使用命中所选副词条数量更多的装备":
        "· When priority is equal, prefer equipment that hits more of the selected sub-stats",
    "· 最低生效等级只控制哪些装备使用副词条优先级": "· The minimum applicable grade only controls which equipment uses sub-stat priority",
    "· 不限制评分等级不会取消套装、卡带主词条，且不改变黑名单当前选择的过滤或零权重语义":
        "· No grade limit does not cancel sets or tapes' main stats, nor change the blacklist's current filter or zero-weight semantics",
    "账号 SQLite 词条权重": "Account SQLite stat weights", "副词条 ": "Sub-stat ", "主词条 ": "Main stat ",
    "部分角色没有可用的完整方案。": "Some characters have no usable complete plan.", "卡带未分配": "Tape unassigned",
    "卡带缺失：缺少 ": "Tape missing: missing ", " 主词条卡带（驱动图纸已匹配）": " main-stat tape (drive blueprint matched)",
    "卡带缺失。": "Tape missing.", "（驱动图纸已匹配，方案将按不完整状态保存）":
        "(the drive blueprint matched; the plan will be saved in an incomplete state)", "任意套装": "Any set",
    "任意主词条": "Any main stat", "：缺少 ": " : missing ", " 主词条卡带": " main-stat tape", "：缺少可组成完整图纸的驱动":
        " : missing drives that form a complete blueprint", "已保存方案与当前固定快照的可用角色不一致。":
        "The saved plan's available characters do not match the current fixed snapshot.",
    "没有可用的账号背包数据库，请先完成背包同步。": "No usable account-backpack database; complete the sync first.",
    "Top-K 必须在 1 到 20 之间。": "Top-K must be between 1 and 20.", "没有可保存的统一分配方案。":
        "No unified allocation plan to save.", "不能用同一角色当前方案中的另一件装备重复占位。":
        "Do not reuse another piece from the same character's current plan to occupy a slot.", " 缺少当前官方蓝图。":
        " is missing the current official blueprint.", " 的手动替换布局未完整覆盖当前官方蓝图。":
        "'s manual replace layout does not fully cover the current official blueprint.", "执行词条配装计算":
        "Run the stat-loadout computation", "保存词条配装方案": "Save the stat-loadout plan", "替换装备 UID ":
        "Replace equipment UID ", " 不在计算固定的背包快照中。": " is not in the calculation-fixed inventory snapshot.",
    "当前临时方案中不存在待替换 UID ": "The current temporary plan has no UID to replace: ",
    "当前方案中不存在角色 ": "The current plan has no character ", " 的评分配置。": "'s score configuration.",
    "当前方案中应恰好存在一个待替换 UID ": "The current plan should have exactly one UID to replace: ",
    " ，实际为 ": " , but has ", " 的借装 UID 无法唯一定位。": "'s borrowed-UID cannot be uniquely located.",
    "已按当前官方蓝图恢复保存方案": "The saved plan is restored per the current official blueprint",
    " 的手动替换方案缺少可验证的装备或评分。": "'s manual replace plan is missing verifiable equipment or score.",
    "用户手动优化替换；跨角色借装时原槽位使用虚拟占位":
        "User manually optimizes the replace; on cross-character borrowing the original slot uses a virtual placeholder",
    " 的手动驱动缺少官方坐标。": "'s manual drive is missing official coordinates.", " 的手动替换布局不符合当前官方蓝图。":
        "'s manual replace layout does not match the current official blueprint.", "当前官方蓝图校验":
        "Current official-blueprint check", "静态数据集中找不到角色 ": "Cannot find the character in the static dataset: ",
    "词条配装。": "Stat-loadout.", "替换装备类型与当前位置不一致。": "The replace-equipment category does not match the current position.",
    "替换驱动形状与当前位置不一致。": "The replace-drive shape does not match the current position.",
    "] 缺少明确的配装槽位保存目标。": "] lacks an explicit loadout-slot save target.", "跨角色借装占位":
        "Cross-character borrowing placeholder", "不属于背包候选池": "Not in the backpack candidate pool",
    "最低生效等级。": "Minimum applicable grade.",
    "副词条黑名单默认最先从驱动候选池硬过滤，不淘汰卡带；开启“黑名单为零权重”后改为在驱动 Top-K 评分中按 0 分计算；套装与卡带主词条随后硬过滤；副词条自选先使用连续前缀的最深候选池，组合无解时逐层放宽，最后回到完整候选池。":
        "· The drive sub-stat blacklist hard-filters first from the drive candidate pool without removing tapes; after enabling “blacklist → zero weight” it counts 0 in the drive Top-K score; sets and tapes' main stats hard-filter next; sub-stat self-selection uses the deepest matching-prefix pool first, then relaxes layer by layer back to the full pool.",
    "已自动读取卡带偏好（v": "Automatically read the tape preference (v", "），正在恢复已保存方案…":
        ", restoring the saved plan…", "已自动读取保存方案。": "Automatically read the saved plan.", " 个角色，卡带偏好 v":
        " character(s), tape preference v", "），但保存方案无法安全恢复。":
        ", but the saved plan cannot be safely restored.", "配置已修改，请重新计算。":
        "The config was modified; recompute.", "暴击率最小值。": "Minimum crit rate.",
    "请先选择至少一个角色。": "Please select at least one character first.", "账号词条权重已更新；已保留角色与卡带选择，请重新计算。":
        "The account stat weights are updated; the character and tape selections are kept; recompute.",
    "词条筛选与优先级说明": "Stat-filter and priority notes", "没有可用的完整背包快照，请先完成背包同步。":
        "No usable complete backpack snapshot; complete the sync first.", "请选择角色并设置优先级。":
        "Select a character and set the priority.", "] 的套装为空，请先在角色管理中选择套装。":
        "]'s set is empty; choose a set in character management first.", "）；未找到与该版本完整对应的已保存方案。":
        "）; no saved plan fully matches this version.", "评分": "Score", "评级": "Rating", "拼图图纸。": "Puzzle blueprint.",
    "词条配装结果": "Stat-loadout results", "卡带 / 驱动 (": "Tape / drive (", " 件)": " pieces)",
    "正在准备 ": "Preparing ", " 的结果…": "'s result…", "一键装配": "One-click assembly",
    "按设置中的装配执行方式装配当前统一方案": "Assemble the current unified plan using the assembly method in settings",
    "模拟游戏内操作，逐步装配当前统一方案": "Simulate in-game operations to assemble the current unified plan step by step",
    "选择角色并调整优先级，然后开始统一配装。": "Select characters and adjust the priority, then start the unified loadout.",
    "重置只影响当前界面": "Reset only affects the current screen", "点击选择角色并调整顺序；“=”表示同级联合分配。角色管理设置会在计算时自动保存到当前账号。":
        "Click to select characters and adjust the order; “=” means same-level joint allocation. Character-management settings are auto-saved to the current account during calculation.",
    "无法读取角色目录。": "Cannot read the character directory.", "用户开始词条配装计算": "User started the stat-loadout computation",
    "正在计算…": "Computing…", "方案已保存。": "The plan is saved.", "词条配装临时结果": "Stat-loadout temporary result",
    "替换已保存为新的 SQLite 配装方案；重新计算会重新生成推荐方案。":
        "Replace is saved as the new SQLite loadout plan; recompute regenerates the recommendation plan.",
    "计算结果属于旧请求或旧账号，已丢弃": "The calculation result belongs to an old request or account; it was discarded",
    "计算完成。背包数据截至 ": "Calculation complete. Inventory data as of ", "计算失败。": "Calculation failed.",
    "装配执行方式无效，请先在设置中重新保存。": "The assembly-execution method is invalid; save it again in settings.",
    "无法替换": "Cannot replace", "当前角色结果已变化，请重新计算。":
        "The current character result has changed; recompute.", "当前计算临时候选池中没有可替换的同套装、同形状装备。":
        "No same-set, same-shape equipment can be replaced in the current calculation's temporary pool.",
    "当前装备不在计算临时池中。": "The current equipment is not in the calculation temporary pool.",
    "候选已先加载该角色完整面板，并按最终权重的隐藏装备评分降序排列；直伤边际收益仅用于展示比较。候选与持有者只来自当前词条配装临时结果，不读取活动配装库；借用其他角色装备后会在其原槽位生成可继续替换的金色占位装备。":
        "Candidates first load the character's full panel and sort by hidden-equipment score under the final weight, descending; the direct-damage marginal gain is only for display comparison. Candidates and owners come only from the current stat-loadout temporary result, not the active-loadout database; after borrowing another character's equipment a gold placeholder that can keep being replaced is generated in the original slot.",
    "请先完成一次有效的配装计算。": "Run a valid loadout calculation first.", "账号已切换": "Account switched",
    "当前计算结果已变化，请重新打开替换窗口。": "The current calculation result has changed; reopen the replace window.",
    "无法开始计算": "Cannot start the calculation", "无法装配": "Cannot assemble", " · 替换优化": " · Replace & optimize",
    "无法": "Cannot", "请在当前账号重新计算后再": "Recompute on the current account, then", "选择保存目标": "Choose a save target",
    "] 的计算方案保存到。": "]'s calculation plan saved to.", "将从 ": "Will borrow from ", " 的临时方案借用，并为其原槽位补入金色占位装备。":
        "]'s temporary plan, and fill its original slot with a gold placeholder.", " · 已锁定": " · Locked",
    "无法从 src 包装载位置解析发行资源目录": "Cannot resolve the packaged resources directory from the src packaging location",
    "全局热键不能为空": "The global hotkey cannot be empty", "热键会话 owner 不能为空": "The hotkey session owner cannot be empty",
    "唤醒全局热键线程失败，可能线程已退出: {}": "Failed to wake the global-hotkey thread; the thread may have exited: {}",
    "全局热键动作执行失败 action={}: {}": "Global-hotkey action failed action={}: {}",
    "全局热键轮询异常，继续监听: {}": "Global-hotkey polling anomaly; continuing to listen: {}",
    "背包同步必须处于稳定监听状态才能管理仓库": "The sync must be in stable-listening mode to manage the warehouse",
    "当前 nte-core 不支持 equipment 状态管理能力": "The current nte-core does not support equipment-state management",
    "未知目标状态。": "Unknown target state.", "Windows 查询失败": "Windows query failed",
    "仅支持 Windows 抓包环境诊断": "Only supports the Windows capture-environment diagnosis",
    "Windows 查询返回了无效对象": "The Windows query returned an invalid object", "核心目录": "Core directory",
    "Npcap 系统目录": "Npcap system directory", "Npcap 安装目录": "Npcap install directory",
    "Windows 查询返回了不可解析结果": "The Windows query returned an unparseable result",
    "未识别到有效装备数据": "No valid equipment data identified", "识别到 3 条有效副词条，等待用户补录 1 条":
        "Identified 3 valid sub-stats; waiting for the user to add the missing 1 stat", "驱": "Drive", "动": "Drive",
    "候选坐标[": "Candidate coordinates[", "一": "One", "高置信形状=": "High-confidence shape=",
    "附近": "Nearby", "最多": "At most", "持续": "Duration", "每层": "Per floor", "每有": "For each",
    "受到": "Receive", "造成": "Deal", "装备者": "Wearer", "史诗": "Epic", "传说": "Legendary", "依旧生效":
        "Still takes effect", "推荐": "Recommended", "装配一个": "Assemble one", "每装配": "Per assembly",
    "图像损坏或无法读取": "Image is corrupted or unreadable", "倒带获得": "Rewind gained",
    "未找到该角色的已保存装配数据。": "No saved assembly data found for this character.",

    # ---- misc / status ----
    "警告": "Warning", "崩溃": "Crash", "确认": "Confirm", "确认清理": "Confirm cleanup", "好的": "OK", "现在": "Now",
    "工作台数据暂时不可用。": "Workbench data is temporarily unavailable.", "刷新 2.0 工作台失败":
        "Failed to refresh the 2.0 workbench", "有 ": " ", "镜像服务": "Mirror service",

    # ---- generic actions / statuses ----
    "计算": "Calculate", "计算中...": "Computing…", "计算失败": "Calculation failed",
    "全部": "All", "无": "None", "无已保存配装": "No saved loadouts",
    "上一页": "Previous", "下一页": "Next", "下一步": "Next Step",
    "任务": "Task", "任务已创建，等待执行": "Task created; waiting to execute.",
    "进行中": "In progress", "已完成": "Done", "已结束": "Finished",
    "已生成": "Generated", "已保存": "Saved", "已还原": "Restored",
    "已完成还原。": "Restoration complete.", "已取消": "Cancelled",
    "已检测到": "Detected", "未检测到": "Not detected",
    "未选择": "Not selected", "就绪": "Ready", "系统就绪": "System ready",
    "状态": "Status", "正常": "Normal", "未知": "Unknown", "状态未知": "Unknown status",
    "同步中": "Syncing…", "同步失败": "Sync failed",
    "加载中": "Loading…", "读取中": "Loading…", "读取中…": "Loading…",
    "下载中": "Downloading…", "部署中": "Deploying…", "还原中": "Restoring…",
    "采集中": "Capturing…", "采集中：已收到实时伤害数据。": "Capturing: real-time damage data received.",
    "采集中：进入战斗后将实时显示队伍伤害。": "Capturing: team damage shows live once combat begins.",
    "采集中…": "Capturing…", "诊断中…": "Diagnosing…",
    "失败": "Failed", "保存失败": "Save failed", "保存中": "Saving…",
    "保存成功": "Saved", "保存稳定背包失败，后台将自动重试": "Failed to save the stable inventory snapshot; the background will retry automatically.",
    "下载或启动安装程序失败，请稍后重试；若仍失败，可前往下方项目页面尝试下载。": "Failed to download or launch the installer; try again later. If it still fails, you can download it from the project page below.",
    "更新检查失败": "Update check failed", "更新检查完成": "Update check complete",
    "更新检查…": "Checking for updates…", "检查失败": "Check failed",
    "检测失败": "Check failed", "检测游戏位置": "Detect game location",
    "未自动找到 HTGame.exe。你可以手动填写或选择文件，定位步骤如下。": "HTGame.exe was not found automatically. You can enter or pick a file manually using the steps below.",
    "检测到多个 HTGame.exe，请选择正在使用的游戏。": "Multiple HTGame.exe were found; select the one that is running.",

    # ---- primary navigation ----
    "工作台": "Workbench", "游戏": "Game", "仓库": "Warehouse",
    "角色": "Characters", "配装": "Loadouts", "战报": "Battle Reports",
    "鉴定": "Identify", "工具": "Tools", "设置": "Settings",
    "快捷访问": "Quick access", "快捷操作": "Quick actions",
    "新手向导": "Newcomer guide", "关于我们": "About us", "致谢": "Credits",
    "支持我们": "Support us", "获取 CDK": "Get a CDK", "项目页面": "Project page",

    # ---- common save / persistence messages ----
    "保存官方配装方案必须显式指定计算使用的稳定背包快照": "Saving an official loadout plan requires explicitly specifying the stable inventory snapshot used for the calculation.",
    "保存配装方案必须显式指定计算使用的稳定背包快照": "Saving a loadout plan requires explicitly specifying the stable inventory snapshot used for the calculation.",
    "保存自建角色额外形状失败": "Failed to save the custom role's extra shape.",
    "保存自建角色默认套装失败": "Failed to save the custom role's default set.",
    "无法保存优化偏好版本": "Cannot save the optimization preference version.",
    "无法保存自建角色底盘": "Cannot save the custom role's chassis.",
    "无法保存装配方案": "Cannot save the loadout plan.",
    "无法保存角色养成指针": "Cannot save the character growth pointer.",
    "无法保存角色实例映射": "Cannot save the character instance mapping.",
    "无法保存角色词条权重": "Cannot save the character stat weights.",
    "无法保存角色额外形状加成": "Cannot save the character extra-shape bonus.",
    "无法导入背包快照": "Cannot import the inventory snapshot.",
    "刷新未修改的角色词条权重": "Cannot refresh the unchanged character stat weights.",
    "无法重置角色养成指针": "Cannot reset the character growth pointer.",
    "无法重置角色词条权重": "Cannot reset the character stat weights.",
    "没有可保存的装配方案": "No loadout plan to save.",
    "没有可保存的快照": "No snapshot to save.",
    "没有可导入的游戏内方案。": "No in-game plan available to import.",
    "没有可鉴定的稳定背包快照": "No stable inventory snapshot available to identify.",
    "没有可保存的稳定背包快照": "No stable inventory snapshot available to save.",
    "当前账号还没有可用于极速装配的稳定背包快照": "This account has no stable inventory snapshot usable for fast assembly yet.",
    "已保存稳定背包快照": "Stable inventory snapshot saved.",
    "已刷新公共角色与弧盘模板": "Public character and halo templates refreshed.",
    "已合并局部装备状态，不变更完整背包快照": "Merged the partial equipment state without changing the full inventory snapshot.",
    "已按保留策略清理历史背包快照": "Cleared historical inventory snapshots per the retention policy.",

    # ---- shared dialog prompts ----
    "确定继续吗？": "Confirm to continue?", "确定删除这条预留规则？": "Confirm deleting this placeholder rule?",
    "确定替换": "Confirm replacement", "确定清理历史快照": "Confirm clearing historical snapshots.",
    "确认部署装备插件": "Confirm deploying the equipment plugin.",
    "两个锁定方案占用了同一装备，无法自动修复；请先解除其中一个方案的锁定": "Two locked plans use the same equipment and cannot be auto-repaired; unlock one of them first.",
    "不能借用锁定槽位方案中的装备；请先解除原槽位锁定": "Cannot borrow equipment from a locked slot plan; unlock the original slot first.",
    "两个锁定方案不能重复使用同一装备。": "Two locked plans cannot reuse the same equipment.",
    "已取消 Mirror 下载。": "Mirror download cancelled.",
    "已取消更新下载安装包": "Update download package cancelled.",
    "用户取消 Mirror 下载": "User cancelled the Mirror download.",
    "切换主题需要重启应用，是否现在重启并应用？": "Switching the theme requires restarting the app. Restart and apply now?",
    "丢弃账号切换前的角色图纸结果": "Discard the character blueprint results captured before the account switch.",
    "请勿在同步期间切换账号": "Do not switch accounts during sync.",
    "已选择“指定角色”，请在管理界面选择至少一个评估角色。": "\"Designated roles\" selected; choose at least one evaluation role in the management screen.",
    "确定继续吗？": "Continue?",
    "确定要从当前配装页移除所有已保存方案吗？": "Remove all saved plans from this page?",
    "确认清理历史快照": "Clear old snapshots?",
    "请先完成一次背包同步。": "Please sync your inventory once first.",
    "请先选择培养角色，再生成推荐。": "Choose training roles first, then generate recommendations.",
    "请先选择冲分角色，再生成少角冲分推荐。": "Choose push-score roles first, then generate the recommendation.",
    "请先阅读风险提示，并勾选确认自愿使用装备插件、承担相应风险。": "Read the risk notice first, then check the box to confirm you'll use the equipment plugin at your own risk.",
    "请切回游戏，手动点击要录入的 NEW 装备。": "Switch back to the game and tap the NEW equipment to record it.",
    "请确保此时已选中第一排第一个驱动/卡带": "Make sure the first item in the top row is selected.",
    "扫描失败": "Scan failed",
    "扫描完成": "Scan complete",
    "扫描已停止": "Scan stopped",
    "扫描器初始化完成，模板已加载。": "Scanner ready; templates loaded.",
    "扫描已开始": "Scan started",
    "单件鉴定失败": "Single-item identify failed",
    "单件鉴定完成": "Single-item identify complete",
    "已停止": "Stopped",
    "已锁定": "Locked",
    "已弃置": "Discarded",
    "已装备": "Equipped",
    "已装": "Installed",
    "完毕": "Done",
    "无效果": "No effect",
    "进行中": "In progress",
    "未检测到": "Not found",
    "方案已保存": "Plan saved",
    "保存稳定背包失败，将自动重试": "Couldn't save the backup inventory; it'll retry automatically.",
    "库存为空": "Inventory is empty",
    "库存数据已生成": "Inventory data generated",
    "方案历史和任务记录会保留，但这些方案不再参与装配。": "Plan history and task records are kept, but these plans won't be used for assembly anymore.",
    "已清空未锁定方案。以下方案因计算锁定而保留：": "Cleared unlocked plans. These are kept because they're locked by a calculation:",
    "背包同步尚未启动": "Inventory sync hasn't started",
    "背包同步已停止": "Inventory sync stopped",
    "背包同步服务已停止": "Inventory sync service stopped",
    "背包已同步，正在后台监听变化": "Inventory synced; watching for changes in the background.",
    "背包同步完成，正在后台监听变化": "Inventory sync done; watching for changes in the background.",
    "背包变化已撤销，继续后台监听": "Inventory change reverted; watching for changes in the background.",
    "收到未变更的背包快照，继续监听": "Got an unchanged inventory snapshot; keeping the background check running.",
    "战报采集中": "Capturing battle report…",
    "战报采集失败": "Battle report capture failed",
    "战报采集结束": "Battle report capture ended",
    "战报采集已结束并自动保存。": "Battle report capture finished and saved automatically.",
    "战报采集已结束；没有有效伤害，未保存记录。": "Battle report capture ended; no valid damage recorded.",
    "最终战报摘要已保存": "Final battle report summary saved",
    "战报采集期间阻止账号切换": "Account switching is paused during battle report capture.",
    "装备插件部署失败": "Equipment plugin deploy failed",
    "装备插件部署完成": "Equipment plugin deploy complete",
    "装备插件还原失败": "Equipment plugin restore failed",
    "装备插件还原完成": "Equipment plugin restore complete",
    "装备插件还原中": "Restoring equipment plugin…",
    "配装方案已变化，请刷新后重试。": "The loadout plan changed; refresh and try again.",
    "配装槽位不存在或已归档": "The loadout slot doesn't exist or is archived.",
    "锁定方案不能删除；请先解除锁定": "Locked plans can't be deleted; unlock them first.",
    "空方案不能锁定": "An empty plan can't be locked",
    "至少选择一个配装槽位": "Choose at least one loadout slot",
    "至少保存一个槽位方案": "Save at least one slot plan",
    "装配任务运行中": "Assembly task in progress",
    "装配任务至少需要一个角色": "An assembly task needs at least one character",
    "装配任务项不存在": "The assembly task item doesn't exist",
    "停止同步": "Stop sync",
    "启动背包同步": "Start inventory sync",
    "启动背包同步服务": "Start the inventory sync service",
    "还原装备插件": "Restore the equipment plugin",
    "保存全部账号共享的额外形状覆盖": "Save the extra-shape overlay shared across all accounts",
    "保存在当前账号": "Save to the current account",
    "删除自建角色失败": "Failed to delete the custom character.",
    "未命名": "Unnamed",
    "请选择下载网盘": "Choose a download site.",
    "请选择要手动启用的网卡：": "Choose a network card to enable manually:",
    "选择游戏主程序": "Choose the game's main program",
    "选择游戏位置": "Choose the game location",
    "选择分配类型后，必须至少选择一种分配品质。": "After choosing a distribution type, pick at least one quality.",
    "软件更新": "Software update",
    "运行日志": "Run log",
    "选中 0 件": "0 selected",
    "已到达底部，扫描结束": "Reached the bottom; scan finished.",
    "已加载当前稳定背包摘要": "Loaded the current stable inventory summary.",
    "已接收背包快照候选，等待内容稳定": "Received the inventory snapshot candidate; waiting for it to stabilize.",
    "流水线扫描已取消，解析结果不会写入库存。": "Pipeline scan cancelled; parse results won't be written to inventory.",
    "当前状态无需修改。": "No changes needed for the current state.",
    "未找到要锁定的配装方案": "Couldn't find a loadout plan to lock",
    "已选择“指定角色”，请在管理界面选择至少一个评估角色。": "\"Designated roles\" selected; choose at least one evaluation role in the management screen.",
    "👤 角色": "👤 Characters",
    "💎 配装": "💎 Loadouts",
    "📊 战报": "📊 Battle Reports",
    "📦 仓库": "📦 Warehouse",
    "🔍 鉴定": "🔍 Identify",
    "🔧 设置": "🔧 Settings",
    "🧰 工具": "🧰 Tools",
    "已启用扫描后管理：扫描解析后会继续计算并同步弃置/锁定状态。": "Scan-after management is on; after scanning it keeps syncing discard and lock states.",
    "扫描开始后不要切换排序、筛选、滚动或手动操作背包。": "Don't switch sorting, filtering, scrolling, or manually edit the inventory after scanning starts.",
    "本次未配置角色优先级，已仅生成/更新 SQLite 背包快照，未进行配装计算。": "No character priority was set this time; only the inventory snapshot was generated or updated, with no loadout calculation.",
    "检测到库存减少；如游戏内未分解库存，请重新在游戏登录页面背包同步。": "Inventory count went down; if you didn't disassemble anything in-game, re-sync the inventory from the game login screen.",
    "注意：丢失用于对比的截图，请重新全量扫描，或不要使用全自动增量扫描。": "Note: the reference screenshot is missing. Run a full scan again, or stop using auto incremental scanning.",
    "接收到结束指令，半自动任务结束": "Received the stop command; the semi-auto task is done.",
    "（无需卸下）": "No need to take off",
    "（无需换上）": "No need to equip",
    "(日志已关闭)": "Logging off",
    "[状态管理] 未能建立图纸可用角色映射，已退回全角色评分": "[State management] Couldn't map blueprint-ready characters, fell back to scoring all characters.",
    "[状态管理] 没有需要同步的游戏内状态变更": "[State management] No in-game state changes to sync.",
    "· 保存：记住当前顺序和配置": "· Save: keep the current order and settings",
    "· 读取：打开上次保存的内容": "· Load: open the last saved content",
    "· 重置：清空当前选择": "· Reset: clear the current selection",
    "· 恢复：找回本次重置前的内容": "· Restore: recover what was before this reset",
    "← 卸下（旧）": "← Take off (old)",
    "→ 换上（新）": "→ Equip (new)",
    "⏳ 计算中...": "⏳ Calculating...",
    "⚡  计算": "⚡ Calculate",
    "一致": "Consistent",
    "一键导入中不能重复包含同一角色。": "You can't add the same character twice with one-click import.",
    "不一致或无法读取": "Inconsistent or unreadable",
    "不能少于命中数量": "Can't be fewer than the number of hits",
    "主角游戏名:": "Main character game name:",
    "主角装配未返回结果": "Main-character assembly returned no result",
    "主题颜色:": "Theme color:",
    "以下信息可直接复制后发送用于排查；本操作不会执行装备、复制或修改 DLL。": "The info below can be copied and sent for troubleshooting; this action won't deploy equipment, copy, or change any DLL.",
    "以下角色存在无法安全确定的角色实例 UID，未执行极速装配：": "The following characters have instance UIDs that can't be safely confirmed, so fast apply wasn't used:",
    "以下角色尚未获取到可用的角色实例 UID，未执行极速装配：": "The following characters haven't got a usable instance UID, so fast apply wasn't used:",
    "优化": "Optimize",
    "优化偏好档案不存在或已停用": "The optimization preference profile doesn't exist or is disabled.",
    "修复后仍存在被多个激活方案占用的装备": "Some equipment is still claimed by multiple active plans after the fix.",
    "修改指令已全部提交，正在等待游戏产生新的完整背包快照…": "All edit commands were sent; waiting for the game to produce a fresh complete inventory snapshot…",
    "候选已按该角色最终权重的隐藏装备评分降序排列；直伤边际收益仅用于展示比较。所有卡片均按官方满级主属性计算。": "Candidates are ordered by hidden equipment score for this character's final weights; direct-damage marginal gains are for display only. All cards are based on official max-level main stats.",
    "候选装备": "Candidate equipment",
    "候选装备与当前装备": "Candidate equipment vs current",
    "全角色方案": "All-roles plan",
    "全部截图解析会读取文件夹根目录下所有截图，可能导致旧截图重复写入库存。": "Full-scan parsing reads every screenshot in the folder root, which can overwrite inventory with old screenshots.",
    "全量扫描库存数量必须大于 0。": "The full-scan inventory count must be greater than 0.",
    "全量扫描未完整结束，临时截图未替换当前根目录。": "The full scan didn't finish; temporary screenshots haven't replaced the root folder.",
    "当前角色优先级方案已保存，可随时读取该方案。": "The current character-priority plan is saved and ready to read anytime.",
    "当前已是最新版本，无法下载历史旧版本。": "You're on the latest version; older versions can't be downloaded.",
    "当前扫描或鉴定任务仍使用本账号的截图与数据库。请等待任务结束或取消扫描后再切换账号。": "The current scan or identification task is still using this account's screenshots and database; wait for it to end or cancel the scan before switching accounts.",
    "当前游戏内装备不能形成完整方案。": "The in-game equipment can't form a complete plan.",
    "当前系统不支持自动管理员重启，主题设置已取消。": "This system doesn't support auto admin-restart; theme changes are cancelled.",
    "当前系统未提供 Windows 探测": "This system doesn't provide Windows detection.",
    "当前装备": "Current equipment",
    "当前装备不在计算临时候选池中。": "The current equipment isn't in the temporary candidate pool.",
    "当前装配任务仍在用本账号的数据和游戏状态。请等待任务结束，或在自动装配中按 F12 停止后再切换账号。": "The assembly task is still using this account's data and game state; wait for it to end, or press F12 to stop auto-assembly before switching accounts.",
    "当前面板权重:": "Current panel weights:",
    "已发现可连接的装备插件命名管道。": "Found a connectable equipment-plugin named pipe.",
    "已发现装备插件命名管道，但当前没有空闲连接实例；请结合极速装配运行日志判断是否为连接时机或超时问题。": "Found an equipment-plugin named pipe, but no idle connection; check the fast-apply log to see if this is a timing or timeout issue.",
    "已注册工作区与本程序部署记录:": "Registered workspace and this program's deployment record:",
    "已编辑的装备不在当前稳定背包快照中": "The edited equipment isn't in the current stable inventory snapshot.",
    "已选择游戏目录；部署前仍需确认": "Selected the game folder; still confirm before deploying.",
    "应用主窗口开始初始化": "App main window starting initialization",
    "应用正在停止后台服务并退出": "App is stopping background services and quitting",
    "开始切换账号": "Switching accounts",
    "开始战报采集": "Starting battle report capture",
    "开始检查更新": "Checking for updates",
    "开始自动检测游戏位置": "Auto-detecting game location",
    "开始诊断装备插件": "Diagnosing the equipment plugin",
    "开始还原装备插件": "Restoring the equipment plugin",
    "开始部署装备插件": "Deploying the equipment plugin",
    "开始鉴定": "Starting identification",
    "弃置模块": "Discard module",
    "失败角色已重置，等待重试": "Failed character reset; waiting to retry.",
    "安装程序下载失败，请稍后重试。": "Installer download failed; please try again later.",
    "安装程序下载完成后未找到文件。": "Installer download finished but the file wasn't found.",
    "安装程序下载完成，正在自动启动…": "Installer download done; starting automatically…",
    "安装程序已启动，当前程序即将退出。": "Installer started; this program will quit shortly.",
    "安装程序文件不存在。": "The installer file doesn't exist.",
    "官方推荐主属性:": "Official recommended main stat:",
    "官方配装预设未参与选优；跨角色原生 UID 不重复": "Official loadout presets weren't part of the optimization; native UIDs don't repeat across characters.",
    "实时日志输出:": "Live log output:",
    "对比槽位:": "Compare slot:",
    "额外形状与账号基础权重不会重置，是否继续？": "Extra shapes and account base weights won't reset; continue?",
    "将当前账号所有角色的等级、觉醒、技能和弧盘恢复为公共模板。": "Reset this account's characters' level, awakening, skills, and halo to the public template.",
    "小攻击": "Small attack",
    "小生命": "Small HP",
    "小防御": "Small defense",
    "尚无可导出的稳定背包快照": "No stable inventory snapshot to export yet",
    "尚无稳定背包快照": "No stable inventory snapshot yet",
    "尚无稳定背包快照，无法管理仓库": "No stable inventory snapshot yet; can't manage the warehouse.",
    "尚无稳定背包快照，请先在首页启动背包同步并进入游戏": "No stable inventory snapshot yet; start inventory sync from the home page and enter the game first.",
    "尚未生成": "Not generated yet",
    "尚未选择 HTGame.exe": "HTGame.exe not chosen yet",
    "尝试下载": "Try download",
    "属性权重不能小于 0": "Attribute weight can't be less than 0.",
    "工具设置": "Tool settings",
    "已下发": "Sent",
    "已保留锁定方案:": "Kept the locked plan(s):",
    "已到达底部，扫描结束": "Reached the bottom; scan finished.",
    "流水线扫描已取消，解析结果不会写入库存。": "Pipeline scan cancelled; parse results won't be written to inventory.",
    "当前状态无需修改。": "No changes needed for the current state.",
    "未找到要锁定的配装方案": "Couldn't find a loadout plan to lock",
    "同步异常": "Sync error",
    "同步设置": "Sync settings",
    "同步设置已保存。": "Sync settings saved.",
    "后台监听": "Listening in background",
    "后台背包同步已停止，数据库中的稳定快照仍可用于计算。": "Background inventory sync stopped; the stable snapshot in the database is still usable for calculations.",
    "启动中": "Starting",
    "启动分配模式: 全局最优 (匈牙利算法)": "Starting allocation: global optimum (Hungarian algorithm)",
    "启动分配模式: 角色优先": "Starting allocation: role priority",
    "命中": "Hit",
    "命名管道检测": "Named pipe detection",
    "命名管道访问被拒绝：请检查应用与游戏是否以相同权限级别运行。": "Named pipe access denied; check that the app and game run at the same permission level.",
    "品质": "Quality",
    "场景": "Scene",
    "培养策略": "Growth strategy",
    "基础加成:": "Base bonus:",
    "复制诊断": "Copy diagnostics",
    "变化": "Changed",
    "同一次保存不能重复覆盖同一配装槽位": "A single save can't overwrite the same loadout slot twice.",
    "同一装配方案不能重复使用相同 UID": "One loadout plan can't reuse the same UID twice.",
    "名称:": "Name:",
    "含虚拟占位装备的方案不能锁定": "Plans with virtual placeholder equipment can't be locked.",
    "基础技能等级必须至少为 1。": "The base skill level must be at least 1.",
    "扫描期间前台窗口发生变化": "The front window changed during scanning.",
    "扫描期间游戏客户区尺寸或位置发生变化": "The game client size or position changed during scanning.",
    "批量保存中不能重复覆盖同一角色": "Batch save can't overwrite the same character twice.",
    "批量游戏内导入必须为每个角色指定配装槽位，不能混用旧主力入口。": "Bulk in-game import must set a loadout slot for each character; you can't mix it with the old main-slot entry.",
    "技能伤害倍率不能为负数。": "The skill damage multiplier can't be negative.",
    "技能倍率档位数必须至少为 1。": "The skill multiplier steps must be at least 1.",
    "抓包 DLL 候选:": "Capture DLL candidate:",
    "抓包环境已满足枚举条件；若同步仍失败，请提交同步阶段错误。": "The capture environment meets the enumeration conditions; if sync still fails, report a sync-stage error.",
    "抓取网卡": "Capture NIC",
    "拼图图纸:": "Puzzle blueprint:",
    "按当前稳定快照": "By the current stable snapshot",
    "提供协议解析核心程序以及装配插件支持": "Provides the protocol-parsing core and assembly-plugin support",
    "提供角色评分标准与词条权重参考": "Provides character scoring standards and sub-stat weight references",
    "提示": "Tip",
    "搜索角色（支持拼音）...": "Search characters (supports pinyin)…",
    "收件箱为空，没有新的截图需要处理。": "Inbox is empty; no new screenshots to process.",
    "收到未变更的背包快照，继续监听": "Received an unchanged inventory snapshot; keeping the background check running.",
    "文件不完整或未注册": "File incomplete or unregistered",
    "文件不是 NTE 本机公共覆盖数据库": "File isn't the NTE local public-coverage database",
    "文件不是 NTE 用户数据库": "File isn't the NTE user database",
    "文件不是 NTE 静态游戏数据库": "File isn't the NTE static game database",
    "新方案": "New plan",
    "方案中存在重复装备 UID": "The plan has a repeated equipment UID.",
    "方案存在无效装备 UID": "The plan has an invalid equipment UID.",
    "方案存在无效装备 UID，不能锁定": "The plan has an invalid equipment UID; can't lock.",
    "方案存在非真实装备，不能锁定": "The plan has non-real equipment; can't lock.",
    "无法保存公共额外形状覆盖": "Can't save the public extra-shape overlay.",
    "无法修复激活装配方案的装备占用冲突": "Can't fix the equipment-usage conflict in the active loadout plan.",
    "无法创建一键装配任务": "Can't create a one-click assembly task.",
    "无法创建优化偏好档案": "Can't create the optimization preference profile.",
    "无法创建可写数据目录，请检查安装目录或用户权限。": "Can't create a writable data folder; check the install folder or user permissions.",
    "无法创建自建角色": "Can't create the custom character.",
    "无法创建运行日志文件，请检查日志目录是否可写": "Can't create the run log; check that the log folder is writable.",
    "无法创建配装槽位": "Can't create the loadout slot.",
    "无法初始化公共覆盖数据库": "Can't initialize the public-coverage database.",
    "无法初始化用户数据库": "Can't initialize the user database.",
    "无法初始化角色词条权重": "Can't initialize character sub-stat weights.",
    "无法删除公共额外形状覆盖": "Can't delete the public extra-shape overlay.",
    "无法删除配装方案": "Can't delete the loadout plan.",
    "无法刷新未修改的角色词条权重": "Can't refresh the unchanged character sub-stat weights.",
    "无法升级用户数据库结构": "Can't upgrade the user database structure.",
    "无法原子覆盖激活装配方案": "Can't atomically overwrite the active loadout plan.",
    "无法更新配装锁定状态": "Can't update the loadout lock state.",
    "无法记录公共覆盖数据迁移": "Can't record the public-coverage data migration.",
    "无特定偏好": "No specific preference",
    "既有分配策略返回了重复的原生装备 UID": "The existing allocation strategy returned a repeated native UID.",
    "既有求解器未能生成满足约束的完整候选": "The existing solver couldn't produce a complete candidate set that meets the constraints.",
    "旧方案": "Old plan",
    "旧版公共覆盖差异迁移失败": "Old public-coverage differential migration failed.",
    "旧版公共额外形状迁移失败；备份已保留且新版静态库未修改": "Old public extra-shape migration failed; the backup is kept and the new static library is unchanged.",
    "替换装备已在当前方案中使用": "The replacement equipment is already used in the current plan.",
    "战报上下文状态无效": "The battle report context is invalid.",
    "战报保留上限已超出，但没有足够的可淘汰记录": "The battle report retention limit is exceeded, but there aren't enough records to retire.",
    "战报保留状态无效": "The battle report retention is invalid.",
    "战报原始 JSON 不存在": "The battle report's original JSON doesn't exist.",
    "战报原始 JSON 顶层不是对象": "The top level of the battle report's original JSON isn't an object.",
    "战报提交后不存在": "The battle report doesn't exist after submission.",
    "战报目标数据库与冻结账号不一致": "The battle report's target database doesn't match the frozen account.",
    "战报角色索引损坏": "The battle report's character index is corrupt.",
    "战报账号上下文已经变化": "The battle report's account context has changed.",
    "战报采集失败。": "Battle report capture failed.",
    "战报采集已结束。": "Battle report capture ended.",
    "战报采集已结束，未取得最终摘要，未保存记录。": "Battle report capture ended; no final summary obtained and no record saved.",
    "快照维护": "Snapshot maintenance",
    "快照维护完成": "Snapshot maintenance complete",
    "快速鉴定": "Rapid identification",
    "忽略紧随角色实例快照后的旧格式背包事件": "Ignore the old-format inventory event that follows a character-instance snapshot.",
    "忽略重复或乱序的 generation/sequence": "Ignore repeated or out-of-order generation/sequence",
    "总攻击力": "Total attack",
    "总生命值": "Total HP",
    "总评": "Overall score",
    "总防御力": "Total defense",
    "恢复全部账号共享的额外形状发行默认值": "Reset the shared extra shapes to their released defaults across all accounts.",
    "恢复当前账号角色基础权重默认值": "Reset this account's characters' base weights to defaults.",
    "扫描后管理目标已生成，但当前扫描器不支持状态同步，已跳过游戏内处理。": "Scan-after-management target generated, but the current scanner doesn't support state sync; in-game handling was skipped.",
    "手动保存的当前战报被意外淘汰": "The currently saved battle report was unexpectedly retired.",
    "手动选择的角色实例与当前主角装配目标不匹配": "The manually chosen character instance doesn't match the current main-character assembly target.",
    "打包插件缺失：请重新安装完整应用包": "Packed plugin missing; please reinstall the full app package.",
    "扩展至完整背包候选后仍无法形成完整全队方案（角色间形状需求冲突）": "Even after expanding to full inventory candidates, no complete team plan could be formed (shape conflicts between characters).",
    "报告仅保留抓包所需的核心、Npcap 驱动、网卡和 DLL 线索；不会启动抓包、保存原始数据或显示 IP/MAC 地址。": "The report only keeps the core, Npcap driver, NIC, and DLL clues needed for capture; it won't start capture, save raw data, or show IP/MAC addresses.",
    "按 B 返回后未检测到背包第一页第一格，已停止扫描后管理以避免误操作。": "After pressing B to go back, the first item on inventory page 1 wasn't detected; scan-after management stopped to avoid a mistaken action.",
    "按 Y 后未检测到强化详情页，已停止扫描后管理以避免误操作。": "After pressing Y, the upgrade detail page wasn't detected; scan-after management stopped to avoid a mistaken action.",
    "接收中": "Receiving",
    "接收到全局停止键指令，已紧急停止": "Received the global stop key; emergency stop engaged.",
    "未找到该角色的活动配装方案": "No active loadout plan found for this character.",
    "未提供原因": "Reason not provided",
    "未识别到奖励场景": "Reward scene not recognized",
    "未知错误": "Unknown error",
    "未获取到有效截图": "No valid screenshot obtained",
    "未记录": "Not recorded",
    "未选择有效的 HTGame.exe": "No valid HTGame.exe selected",
    "末页计划超出可见库存网格": "The last page plan exceeds the visible inventory grid.",
    "来自随程序静态数据库": "From the bundled static database",
    "查看两种培养策略的差异": "See the difference between the two growth strategies",
    "查看方案": "View plan",
    "查看评分等级对应的目标百分比": "View the target percentages for each score grade",
    "查询失败:": "Query failed:",
    "查询结果无效": "The query result is invalid.",
    "查询返回无效结果": "The query returned an invalid result.",
    "核心未提供": "The core wasn't provided.",
    "核心组件没有返回装配后的新稳定快照": "The core component didn't return a new stable snapshot after assembly.",
    "核心调用失败": "Core call failed.",
    "检查更新失败": "Failed to check for updates",
    "检测到多个 HTGame.exe，请选择正在使用的游戏：": "Multiple HTGame.exe files detected; choose the game in use:",
    "槽位名称:": "Slot name:",
    "正式低负载模式": "Official low-load mode",
    "每个激活方案至少需要一件装备": "Each active plan needs at least one piece of equipment.",
    "没有可用图纸或无法凑齐图纸所需形状": "No blueprint available, or the blueprint's required shapes can't be assembled.",
    "没有同套装、同形状且未被当前方案使用的可替换装备。": "No replaceable equipment of the same set and shape that isn't used by the current plan.",
    "没有需要清理的文件。": "No files need cleaning up.",
    "活动配装兼容入口只能覆盖主力槽位；备用槽位请使用槽位保存接口": "The active loadout compat entry can only cover the main slot; use the slot-save interface for backup slots.",
    "深渊识别状态与战斗上下文不一致": "The abyss recognition state doesn't match the battle context.",
    "清理完成": "Cleanup done",
    "游戏主程序:": "Game main program:",
    "游戏背包已更新，请等待仓库自动刷新后重新编辑": "The game inventory is updated; wait for the warehouse to refresh, then edit again.",
    "激活装配方案必须记录来源背包快照": "The active loadout plan must record the source inventory snapshot.",
    "点击下方候选卡片进行比较。": "Click a candidate card below to compare.",
    "点击下方卡片": "Click the card below",
    "在此生成比较副本": "Generate a comparison copy here",
    "点击选择，并在上方与当前装备比较": "Click to select, then compare with the current equipment above.",
    "状态同步前发送两次左摇杆下推：激活手柄并定位到最后一行末件。": "Before state sync, push the left stick down twice; activate the gamepad and locate the last item in the final row.",
    "状态管理快照至少需要一件装备 UID": "State-management snapshot needs at least one equipment UID.",
    "状态管理目标不在固定稳定快照中": "The state-management target isn't in the fixed stable snapshot.",
    "状态：变动": "Status: changed",
    "状态：已配装": "Status: loaded out",
    "状态：未配装": "Status: not loaded out",
    "状态：锁定": "Status: locked",
    "理论最优": "Theoretical optimum",
    "生成仓库手工状态计划": "Generate a warehouse manual-state plan",
    "用户数据库 DAO 已关闭": "User database DAO is closed.",
    "用户数据库中还没有稳定背包快照": "The user database has no stable inventory snapshot yet.",
    "用户数据库缺少同步设置": "The user database is missing sync settings.",
    "用户数据库缺少账号信息": "The user database is missing account information.",
    "用户数据库迁移脚本包含未结束的 SQL 语句": "The user database migration script contains an unterminated SQL statement.",
    "界面项目顺序不能包含重复项": "The UI item order can't contain duplicates.",
    "留空不限制": "Leave blank for no limit",
    "目标装备不属于当前 SQLite 配装方案": "The target equipment isn't in the current SQLite loadout plan.",
    "目标装备已不在当前稳定快照中": "The target equipment is no longer in the current stable snapshot.",
    "目标账号不存在": "The target account doesn't exist.",
    "真实装配项必须使用正整数原生 UID": "Real assembly items must use positive native UIDs.",
    "确定要从当前配装页移除所有已保存方案吗？": "Remove all saved plans from the current loadout page?",
    "方案历史和任务记录会保留，但这些方案不再参与装配。": "Plan history and task records are kept, but these plans won't be used for assembly anymore.",
    "离线批处理管线启动": "Offline batch pipeline started",
    "程序异常": "Program error",
    "稳定快照包含无效的装备 UID": "The stable snapshot has an invalid equipment UID.",
    "稳定快照投影与原始装备 UID 不一致": "The stable snapshot projection doesn't match the original equipment UID.",
    "稳定背包": "Stable inventory",
    "第一格粉色选框": "The first slot's pink selection frame",
    "等待输入装备数据": "Waiting for equipment data input",
    "等待进入游戏": "Waiting to enter the game",
    "等待进入游戏并接收完整背包": "Waiting to enter the game and receive the full inventory",
    "等待首次同步": "Waiting for the first sync",
    "等级:": "Level:",
    "管理": "Manage",
    "管理槽位:": "Manage slots:",
    "精炼:": "Refine:",
    "紧急停止按键:": "Emergency stop key:",
    "紫色": "Purple",
    "综合方案": "Combined plan",
    "缺失": "Missing",
    "缺失、旧版或非本插件": "Missing, old version, or not this plugin",
    "背包事件 params 必须是对象": "The inventory event params must be an object.",
    "背包同步必须处于稳定监听状态才能一键装配": "Inventory sync must be in a stable listening state for one-click assembly.",
    "背包同步抓包已启动，等待完整背包快照": "Inventory sync capture started; waiting for a full inventory snapshot.",
    "背包同步服务异常停止": "Inventory sync service stopped abnormally.",
    "背包同步服务未能在限定时间内停止": "Inventory sync service didn't stop within the time limit.",
    "背包同步服务未运行，不能修改装备状态": "Inventory sync service isn't running; can't change equipment state.",
    "背包同步服务未运行，不能调用一键装配": "Inventory sync service isn't running; can't call one-click assembly.",
    "背包快照已更新，请刷新仓库并重新确认管理目标": "The inventory snapshot is updated; refresh the warehouse and reconfirm the management target.",
    "背包快照已经变化，请刷新游戏内模式后重试。": "The inventory snapshot has changed; refresh the in-game mode and try again.",
    "背包第一页第一格": "The first item on inventory page 1",
    "背包获取方式:": "Inventory acquisition method:",
    "自动启动:": "Auto-start:",
    "自动检测游戏位置失败": "Failed to auto-detect game location",
    "自动检测游戏位置完成": "Game-location detection complete",
    "自定义底盘必须包含 25 个格位，其中恰好启用 20 格": "The custom chassis must include 25 slots, with exactly 20 enabled.",
    "自定义方案": "Custom plan",
    "自建角色不存在": "The custom character doesn't exist.",
    "至少保留一个配装槽位后才能删除默认槽位": "You must keep at least one loadout slot before deleting the default slot.",
    "至少需要一个官方属性 ID 权重": "At least one official attribute-ID weight is required.",
    "至少需要保存一个槽位方案": "You must save at least one slot plan.",
    "虚拟 Xbox 360 手柄已释放": "The virtual Xbox 360 gamepad is released.",
    "虚拟手柄连接完成": "Virtual gamepad connected.",
    "装备插件诊断失败": "Equipment plugin diagnosis failed.",
    "装备插件诊断完成": "Equipment plugin diagnosis complete.",
    "装配任务引用的稳定背包快照不存在": "The load inventory snapshot referenced by the assembly task doesn't exist.",
    "装配任务角色名称不能为空": "The assembly task's character name can't be empty.",
    "装配任务运行期间阻止账号切换": "Account switching is blocked while an assembly task runs.",
    "装配任务项状态无效": "The assembly task item's status is invalid.",
    "装配方案名称不能为空": "The loadout plan name can't be empty.",
    "装配方案状态不能为空": "The loadout plan status can't be empty.",
    "装配目标中包含重复的配装槽位": "The assembly target contains a repeated loadout slot.",
    "要保存的战报不存在": "The battle report to save doesn't exist.",
    "要取消保存的战报不存在": "The battle report to cancel doesn't exist.",
    "视觉任务运行中": "Vision task in progress",
    "视觉任务运行期间阻止账号切换": "Account switching is blocked while a vision task runs.",
    "角色优先级": "Character priority",
    "角色位于": "Character located at",
    "角色名称不能为空": "The character name can't be empty.",
    "角色名称和游戏内名称须为 1 至 40 个字符": "The character name and in-game name must be 1 to 40 characters.",
    "角色基础": "Character basics",
    "角色局部复核至少需要一件装备 UID": "Per-character verification needs at least one equipment UID.",
    "角色属性汇总": "Character attribute summary",
    "角色数据": "Character data",
    "角色没有可用图纸": "This character has no usable blueprint.",
    "角色边际": "Character margin",
    "角色配置": "Character configuration",
    "角色面板统一按 100% 计算": "The character panel is calculated uniformly at 100%.",
    "解析失败": "Parse failed",
    "解析完成": "Parse complete",
    "计算仓库状态管理目标": "Calculate the warehouse state-management target",
    "规则无效": "The rule is invalid.",
    "该装备已不在当前稳定背包快照中": "The equipment is no longer in the current stable inventory snapshot.",
    "请先保存一套 SQLite 配装方案，再使用替换优化": "Save a SQLite loadout plan first, then use the replacement optimization.",
    "读取仓库稳定快照": "Read the warehouse stable snapshot",
    "读取背包稳定快照中…": "Reading the stable inventory snapshot…",
    "账号": "Account",
    "账号上下文已变化，旧战报未保存。": "The account context has changed; the old battle report wasn't saved.",
    "账号切换完成": "Account switch complete",
    "账号切换被未保存的基础权重修改取消": "The account switch was cancelled by an unsaved base-weight change.",
    "账号切换被未保存的角色修改取消": "The account switch was cancelled by an unsaved character change.",
    "逐网卡过滤原因：协议未提供。": "Filtering by NIC: the protocol didn't provide it.",
    "配装变动": "Loadout change",
    "配装库存投影必须显式指定稳定背包快照": "The loadout inventory projection must explicitly set the stable snapshot.",
    "配装方案": "Loadout plan",
    "配装方案已变化，请刷新后重试": "The loadout plan has changed; refresh and try again.",
    "配装槽位不属于该角色或已经归档": "The loadout slot doesn't belong to this character or is archived.",
    "配装槽位名称必须为 1 到 24 个字符": "The loadout slot name must be 1 to 24 characters.",
    "配装锁定状态已在计算期间变化，请重新计算后再保存": "The loadout lock state changed during calculation; recalculate before saving.",
    "采集异常": "Capture anomaly",
    "重启失败": "Restart failed",
    "重启生效": "Restart applied",
    "重复": "Duplicate",
    "重置失败": "Reset failed",
    "鉴定失败": "Identify failed",
    "鉴定结果": "Identify result",
    "锁定方案不能被覆盖；请先解除锁定": "The locked plan can't be overwritten; unlock it first.",
    "锁定方案不能被重新保存或替换；请先在配装页解除锁定": "The locked plan can't be re-saved or replaced; unlock it on the loadout page first.",
    "锁定方案所在槽位不能归档；请先解除锁定": "The locked plan's slot can't be archived; unlock it first.",
    "锁定方案缺少角色名称，请解除锁定后重新保存": "The locked plan is missing a character name; unlock and re-save.",
    "锁定模块": "Lock module",
    "锁定阈值必须高于弃置阈值。": "The lock threshold must be higher than the discard threshold.",
    "页面要恢复的战报不存在": "The battle report to restore on this page doesn't exist.",
    "额外": "Extra",
    "额外形状": "Extra shape",
    "黑名单为零权重": "Blacklist = zero weight",
    "鼠标全量扫描需要先填写库存数量。": "The mouse full scan needs the inventory count filled in first.",
    "鼠标全量视觉扫描已收到停止指令": "The mouse full visual scan has received the stop command.",
    "鼠标扫描运行环境预检失败:": "Mouse scan environment pre-check failed:",
    "鼠标状态同步已停止": "Mouse state sync stopped.",
    "按住 CTRL 多选": "Hold CTRL to multi-select",
    "账号上下文已变化，旧战报未保存。": "The account context has changed; the old battle report wasn't saved.",
}
