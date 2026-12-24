from typing import Any

from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function
from simplibs.regex.containers._validations import (
    raise_group_flags_require_non_capturing_error,
)
from simplibs.regex.exceptions import SimplibsRegexError


def test_raise_group_flags_require_non_capturing_error_contract(subtests: Any) -> None:
    exc = assert_exception_function(
        subtests,
        raise_group_flags_require_non_capturing_error,
        invalid_params=(),
        exception_type=ParamError,
        error_name="REGEX_GROUP_FLAGS_REQUIRE_NON_CAPTURING_ERROR",
        label="Group modifiers",
        value="flags, capturing=True",
        problem=(
            "`flags`/`flags_off` require `capturing=False` — Python's `re` scoped-flag syntax `(?flags:...)` is always non-capturing.",
            "Scoped flag groups in Python regex cannot capture text.",
        ),
        expected="capturing=False when scoped flags are specified.",
        how_to_fix=(
            "Set `capturing=False` when using `flags` or `flags_off`.",
        ),
        exception=(SimplibsRegexError, ValueError),
        verbose=False,
    )
    assert isinstance(exc, ValueError)