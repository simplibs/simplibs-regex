from typing import Any

from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function
from simplibs.regex.containers._validations import (
    raise_group_atomic_and_flags_conflict_error,
)
from simplibs.regex.exceptions import SimplibsRegexError


def test_raise_group_atomic_and_flags_conflict_error_contract(subtests: Any) -> None:
    exc = assert_exception_function(
        subtests,
        raise_group_atomic_and_flags_conflict_error,
        invalid_params=(),
        exception_type=ParamError,
        error_name="REGEX_GROUP_ATOMIC_AND_FLAGS_CONFLICT_ERROR",
        label="Group modifiers",
        value="atomic=True, flags",
        problem=(
            "`atomic=True` cannot be combined with `flags`/`flags_off`.",
            "Python's `re` syntax does not support scoped flags inside an atomic group opening.",
        ),
        expected="Only one structural modifier (atomic or flags) per group.",
        how_to_fix=(
            "Separate scoped flags and atomic grouping into nested groups.",
        ),
        exception=(SimplibsRegexError, ValueError),
        verbose=False,
    )
    assert isinstance(exc, ValueError)