# 判断角色自选配置适用的分配模式。
"""Mode guards for per-role equipment preference options."""

from __future__ import annotations


def has_role_preference_configs(tape_main_filters, crit_priority_modes, crit_rate_caps=None) -> bool:
    if tape_main_filters:
        return True
    if crit_rate_caps:
        return True
    for config in (crit_priority_modes or {}).values():
        if isinstance(config, dict) and config.get("stats"):
            return True
    return False


def role_preference_mode_error(strategy: str, tape_main_filters=None, crit_priority_modes=None, crit_rate_caps=None) -> str | None:
    if strategy in ("role_priority", "update_mode"):
        return None
    if not has_role_preference_configs(tape_main_filters, crit_priority_modes, crit_rate_caps):
        return None
    return "Self-selected stats and the crit-rate cap apply only to character-priority or incremental-update modes. Change the allocation strategy, or clear the tape-main-stat selection, drive-stat selection and crit-rate cap."
