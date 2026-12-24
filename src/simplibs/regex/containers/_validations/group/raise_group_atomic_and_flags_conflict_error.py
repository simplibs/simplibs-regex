from typing import NoReturn
from simplibs.exception import ParamError
# Outers
from ....exceptions import SimplibsRegexError


def raise_group_atomic_and_flags_conflict_error() -> NoReturn:
    """Raise a structured ParamError when atomic=True is combined with scoped flags."""
    raise ParamError(
        error_name="REGEX_GROUP_ATOMIC_AND_FLAGS_CONFLICT_ERROR",
        label="Group modifiers",
        value="atomic=True, flags",
        problem=(
            "`atomic=True` cannot be combined with `flags`/`flags_off`.",
            "Python's `re` syntax does not support scoped flags inside an atomic group opening.",
        ),
        expected="Only one structural modifier (atomic or flags) per group.",
        how_to_fix="Separate scoped flags and atomic grouping into nested groups.",
        exception=(SimplibsRegexError, ValueError),
    )


_DESIGN_NOTES = """
# raise_group_atomic_and_flags_conflict_error — Atomic and Flags Conflict Guard

## Purpose
Guards Group against combining atomic grouping with scoped flags, which Python regex syntax forbids.
"""