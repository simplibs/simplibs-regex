from typing import Any

from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function
from simplibs.regex.containers._validations import (
    raise_group_ascii_unicode_conflict_error,
)
from simplibs.regex.exceptions import SimplibsRegexError


def test_raise_group_ascii_unicode_conflict_error_contract(subtests: Any) -> None:
    exc = assert_exception_function(
        subtests,
        raise_group_ascii_unicode_conflict_error,
        invalid_params=(),
        exception_type=ParamError,
        error_name="REGEX_GROUP_ASCII_UNICODE_CONFLICT_ERROR",
        label="flags",
        value="ASCII, UNICODE",
        problem=(
            "`Flag.ASCII` and `Flag.UNICODE` cannot both be active simultaneously in a group.",
            "Python's regex engine treats ASCII and UNICODE character matching modes as mutually exclusive.",
        ),
        expected="Only one character-encoding flag (ASCII or UNICODE) per group.",
        how_to_fix=(
            "Keep either Flag.ASCII or Flag.UNICODE in `flags`, but not both.",
            "Example: Group(inner, capturing=False, flags={Flag.ASCII})",
        ),
        exception=(SimplibsRegexError, ValueError),
        verbose=False,
    )
    assert isinstance(exc, ValueError)