# 加权计算页面独立维护的帮助文案，避免普通计算页面的 UI 调整隐式影响本页。
"""User-facing help text owned by the weighted-allocation feature."""


WEIGHTED_STAT_FILTER_HELP = (
    "\u00b7 Blacklist default: a drive with any blacklist affix is excluded from loadouts; once \u201cblacklist = zero weight\u201d is on, they are no longer hard-filtered and their blacklist affix counts as 0 in the drive Top-K score\n\u00b7 Tapes are not affected by the blacklist\n\u00b7 Set and tape main entries are hard filters\n\u00b7 Tape/drive sub-affixes are priorities, not hard filters\n\u00b7 Sequence mode uses the deepest candidate pool with the longest matching prefix first; if there is no solution, it relaxes layer by layer and finally returns to the full candidate pool\n\u00b7 When priorities match, it prefers equipment that hits more of the selected sub-affixes\n\u00b7 Minimum effective grade only controls which equipment uses sub-affix priority\n\u00b7 \u201cNo grade limit for scoring\u201d does not cancel set/tape main entries, and does not change the current blacklist filter or zero-weight choices"
)


WEIGHTED_CRIT_THRESHOLD_HELP = (
    "\u00b7 Stats counted: 5% base + screen affixes + extra drive bonuses\n\u00b7 Does not include arc disk, character growth, weapons, or other buffs\n\u00b7 Leave blank to not limit; if the target isn't met, boost crit first; if still not met, the plan is invalid"
)


WEIGHTED_SET_EFFECT_HELP = (
    "\u00b7 4-piece set: complete the drive shapes of all 4 in the target set\n\u00b7 2-piece set: complete 2 of them, and use extra shapes first for the rest\n\u00b7 No effect: don't require a set; use extra shapes first\n\u00b7 When unset, default to the 4-piece set"
)
