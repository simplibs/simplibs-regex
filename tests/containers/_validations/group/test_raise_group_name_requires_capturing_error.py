from typing import Any

from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function
from simplibs.regex.containers._validations import (
    raise_group_name_requires_capturing_error,
)
from simplibs.regex.exceptions import SimplibsRegexError


def test_raise_group_name_requires_capturing_error_contract(subtests: Any) -> None:
    exc = assert_exception_function(
        subtests,
        raise_group_name_requires_capturing_error,
        invalid_params=(),
        exception_type=ParamError,
        error_name="REGEX_GROUP_NAME_REQUIRES_CAPTURING_ERROR",
        label="Group modifiers",
        value="name, capturing=False",
        problem=(
            "`name` requires `capturing=True` (a named group always captures).",
            "Python's `re` named groups are inherently capturing constructs.",
        ),
        expected="capturing=True when a group name is specified.",
        how_to_fix=(
            "Set `capturing=True` or omit `capturing` when providing a group `name`.",
        ),
        exception=(SimplibsRegexError, ValueError),
        verbose=False,
    )
    assert isinstance(exc, ValueError)