from typing import Any

from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function
from simplibs.regex.containers._validations import (
    raise_group_name_and_flags_conflict_error,
)
from simplibs.regex.exceptions import SimplibsRegexError


def test_raise_group_name_and_flags_conflict_error_contract(subtests: Any) -> None:
    exc = assert_exception_function(
        subtests,
        raise_group_name_and_flags_conflict_error,
        invalid_params=(),
        exception_type=ParamError,
        error_name="REGEX_GROUP_NAME_AND_FLAGS_CONFLICT_ERROR",
        label="Group modifiers",
        value="name, flags",
        problem=(
            "`name` cannot be combined with `flags`/`flags_off`.",
            "Python's `re` syntax does not support scoped flags on a named group opening.",
        ),
        expected="Only one structural modifier (name or flags) per group.",
        how_to_fix=(
            "Apply flags in an enclosing group or separate the named group.",
        ),
        exception=(SimplibsRegexError, ValueError),
        verbose=False,
    )
    assert isinstance(exc, ValueError)