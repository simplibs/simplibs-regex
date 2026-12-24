from typing import Any

import pytest

from simplibs.regex.containers._validations import (
    raise_variable_length_lookbehind_error,
)
from simplibs.exception.exceptions import ParamError
from simplibs.exception.testing import assert_exception_function
from simplibs.regex.exceptions import SimplibsRegexError


@pytest.mark.parametrize(
    "variable_inner",
    [
        "Repeat(DIGIT, min=0, max=None)",
        "Alternation(Literal('a'), Repeat(Literal('b'), 1, 3))",
    ],
)
def test_raise_variable_length_lookbehind_error(subtests: Any, variable_inner: str) -> None:
    exc = assert_exception_function(
        subtests,
        raise_variable_length_lookbehind_error,
        invalid_params=(variable_inner,),
        exception_type=ParamError,
        error_name="REGEX_LOOKAROUND_VARIABLE_LENGTH_LOOKBEHIND_ERROR",
        value=variable_inner,
        label="inner",
        expected="An inner regex pattern with a fixed length.",
        problem="Lookbehind assertions",
        how_to_fix="Ensure the inner pattern uses only fixed-length components",
        exception=(SimplibsRegexError, ValueError),
        verbose=False,
    )
    assert isinstance(exc, ValueError)