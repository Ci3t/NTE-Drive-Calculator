# 集中定义角色优先级、词条、暴击阈值和套装效果帮助文案。
PRIORITY_SAVE_HELP = (
    "\u00b7 Save: keep the current order and settings\n\u00b7 Read: open the last saved content\n\u00b7 Reset: clear the current selection\n\u00b7 Restore: bring back what was here before this reset"
)


STAT_PRIORITY_HELP = (
    "\u00b7 Blacklist: by default, drives with any blacklist affix are excluded from loadouts; once 'Blacklist = zero weight' is on, they are no longer hard-filtered and their blacklist affix scores 0 in drive Top-K scoring\n\u00b7 Belt main stat: only use the selected main stat\n\u00b7 Sub-stats: nearer the top means higher priority; if there's no solution, relax one level at a time and finally return to the full candidate pool\n\u00b7 Consistent priority: switch to choosing by how many selected sub-stats are hit\n\u00b7 Min effective grade: only let gear at or above this grade use sub-stat picking\n\u00b7 No score limit: all scores can participate"
)


CRIT_THRESHOLD_HELP = (
    "\u00b7 Stats counted: 5% base + screen affixes + extra drive bonuses\n\u00b7 Does not include arc disk, character growth, weapons, or other buffs\n\u00b7 Leave blank to not limit; if the target isn't met, boost crit first; if still not met, the plan is invalid"
)


CRIT_RATE_CAP_HELP = (
    "\u00b7 Stats counted: 5% base + screen affixes + extra drive bonuses\n\u00b7 Does not include arc disk, character growth, weapons, or other buffs\n\u00b7 Leave blank to not limit; a plan over the cap is invalid"
)


SET_EFFECT_HELP = (
    "\u00b7 4-piece set: complete the drive shapes of all 4 in the target set\n\u00b7 2-piece set: complete 2 of them, and use extra shapes first for the rest\n\u00b7 No effect: don't require a set; use extra shapes first\n\u00b7 When unset, default to the 4-piece set"
)
