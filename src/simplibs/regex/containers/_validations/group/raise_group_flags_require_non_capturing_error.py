from typing import NoReturn
from simplibs.exception import ParamError
# Outers
from ....exceptions import SimplibsRegexError


def raise_group_flags_require_non_capturing_error() -> NoReturn:
    """Raise a structured ParamError when scoped flags are combined with capturing=True."""
    raise ParamError(
        error_name="REGEX_GROUP_FLAGS_REQUIRE_NON_CAPTURING_ERROR",
        label="Group modifiers",
        value="flags, capturing=True",
        problem=(
            "`flags`/`flags_off` require `capturing=False` — Python's `re` scoped-flag syntax `(?flags:...)` is always non-capturing.",
            "Scoped flag groups in Python regex cannot capture text.",
        ),
        expected="capturing=False when scoped flags are specified.",
        how_to_fix="Set `capturing=False` when using `flags` or `flags_off`.",
        exception=(SimplibsRegexError, ValueError),
    )


_DESIGN_NOTES = """
# raise_group_flags_require_non_capturing_error — Flags Require Non-Capturing Guard

## Purpose
Guards Group against attempting to capture text inside a scoped-flags construct.
"""