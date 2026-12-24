from typing import AbstractSet, NoReturn
from simplibs.exception import ParamError
# Outers
from ....exceptions import SimplibsRegexError
from ....flags import Flag


def raise_flags_off_restricted_error(
    not_turnable_off: AbstractSet[Flag]
) -> NoReturn:
    """Raise a structured ParamError when flags_off contains flags that Python's re cannot turn off."""
    formatted_flags = ", ".join(sorted(f.name for f in not_turnable_off))

    raise ParamError(
        error_name="REGEX_GROUP_FLAGS_OFF_RESTRICTED_ERROR",
        label="flags_off",
        value=formatted_flags,
        problem=(
            f"The following flags cannot be turned off in Python's regex: {formatted_flags}.",
            "Python's `re` module only permits turning off IGNORECASE, MULTILINE, DOTALL, and VERBOSE.",
        ),
        expected="Only turnable-off flags in `flags_off` (ASCII and UNICODE cannot be turned off).",
        how_to_fix=(
            "Remove ASCII or UNICODE from the `flags_off` set.",
            "Example: Group(inner, capturing=False, flags={Flag.ASCII}, flags_off={Flag.IGNORECASE})",
        ),
        exception=(SimplibsRegexError, ValueError),
    )


_DESIGN_NOTES = """
# raise_flags_off_restricted_error — Restricted Flags-Off Guard

## Purpose
Guards Group against attempting to turn off flags (like ASCII, UNICODE) that Python's engine doesn't allow to be scoped-off.
"""