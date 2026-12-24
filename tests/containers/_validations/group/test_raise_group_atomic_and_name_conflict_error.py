from typing import Any

from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function
from simplibs.regex.containers._validations import (
    raise_group_atomic_and_name_conflict_error,
)
from simplibs.regex.exceptions import SimplibsRegexError


def test_raise_group_atomic_and_name_conflict_error_contract(subtests: Any) -> None:
    exc = assert_exception_function(
        subtests,
        raise_group_atomic_and_name_conflict_error,
        invalid_params=(),
        exception_type=ParamError,
        error_name="REGEX_GROUP_ATOMIC_AND_NAME_CONFLICT_ERROR",
        label="Group modifiers",
        value="atomic=True, name",
        problem=(
            "`atomic=True` cannot be combined with `name`.",
            "Python's `re` syntax does not support atomic named groups in a single construct.",
        ),
        expected="Only one structural modifier (atomic or name) per group.",
        how_to_fix=(
            "Use either an atomic group or a named group, but not both simultaneously.",
        ),
        exception=(SimplibsRegexError, ValueError),
        verbose=False,
    )
    assert isinstance(exc, ValueError)