from typing import Any

from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function
from simplibs.regex.containers._validations import (
    raise_flags_off_restricted_error,
)
from simplibs.regex.flags.Flag import Flag
from simplibs.regex.exceptions import SimplibsRegexError


def test_raise_flags_off_restricted_error_contract(subtests: Any) -> None:
    restricted_flags = frozenset({Flag.ASCII})
    formatted_flags = "ASCII"

    exc = assert_exception_function(
        subtests,
        raise_flags_off_restricted_error,
        invalid_params=(restricted_flags,),
        exception_type=ParamError,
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
        verbose=False,
    )
    assert isinstance(exc, ValueError)