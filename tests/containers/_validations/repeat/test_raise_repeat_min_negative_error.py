from typing import Any

import pytest
from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function
from simplibs.regex.containers._validations import (
    raise_repeat_min_negative_error,
)
from simplibs.regex.exceptions import SimplibsRegexError


@pytest.mark.parametrize(
    "invalid_min",
    [-1, -5, -10],
)
def test_raise_repeat_min_negative_error_contract(
    subtests: Any,
    invalid_min: int,
) -> None:
    exc = assert_exception_function(
        subtests,
        raise_repeat_min_negative_error,
        invalid_params=(invalid_min,),
        exception_type=ParamError,
        error_name="REGEX_REPEAT_MIN_NEGATIVE_ERROR",
        label="min",
        value=invalid_min,
        problem=(
            f"Repeat minimum count must be at least 0, but received {invalid_min}.",
            "Repetition counts cannot be negative numbers.",
        ),
        expected="An integer greater than or equal to 0.",
        how_to_fix=(
            "Provide a non-negative integer for the `min` parameter.",
            "Example: Repeat(DIGIT, min=1)",
        ),
        exception=(SimplibsRegexError, ValueError),
        verbose=False,
    )
    assert isinstance(exc, ValueError)