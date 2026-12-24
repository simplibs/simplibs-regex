from typing import Any

import pytest
from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function
from simplibs.regex.containers._validations import (
    raise_repeat_max_less_than_min_error,
)
from simplibs.regex.exceptions import SimplibsRegexError


@pytest.mark.parametrize(
    "min_val, max_val",
    [
        (5, 3),
        (2, 0),
        (1, 0),
    ],
)
def test_raise_repeat_max_less_than_min_error_contract(
    subtests: Any,
    min_val: int,
    max_val: int,
) -> None:
    exc = assert_exception_function(
        subtests,
        raise_repeat_max_less_than_min_error,
        invalid_params=(min_val, max_val),
        exception_type=ParamError,
        error_name="REGEX_REPEAT_MAX_LESS_THAN_MIN_ERROR",
        label="max",
        value=max_val,
        problem=(
            f"Repeat maximum count ({max_val}) cannot be less than minimum count ({min_val}).",
            "The upper bound of a range repetition must be greater than or equal to the lower bound.",
        ),
        expected=f"An integer greater than or equal to min ({min_val}).",
        how_to_fix=(
            f"Ensure `max` is greater than or equal to {min_val}, or omit `max` for unbounded repetition.",
            f"Example: Repeat(DIGIT, min={min_val}, max={min_val + 2})",
        ),
        exception=(SimplibsRegexError, ValueError),
        verbose=False,
    )
    assert isinstance(exc, ValueError)