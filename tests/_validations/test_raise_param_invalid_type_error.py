from typing import Any

import pytest

from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function
from simplibs.regex._validations import (
    raise_param_invalid_type_error,
)
from simplibs.regex.exceptions import SimplibsRegexError


@pytest.mark.parametrize(
    "param_name, expected, value, example",
    [
        ("text", "a str", 5, 'Literal("abc")'),
        ("text", "a str", None, None),
        ("kind", "an AnchorKind member", "START", "AnchorKind.START_STRING"),
        ("kind", "a CharacterTypeKind member", 3.14, None),
    ],
)
def test_raise_param_invalid_type_error_contract(
    subtests: Any,
    param_name: str,
    expected: str,
    value: Any,
    example: Any,
) -> None:

    received_type = type(value).__name__
    how_to_fix = (f"Pass {expected} for parameter '{param_name}'.",)
    if example:
        how_to_fix += (f"Example: {example}",)

    exc = assert_exception_function(
        subtests,
        raise_param_invalid_type_error,
        invalid_params=(param_name, expected, value, example),
        exception_type=ParamError,
        error_name="REGEX_PARAM_INVALID_TYPE_ERROR",
        label=param_name,
        expected=expected,
        value=value,
        problem=(
            f"Parameter '{param_name}' received {value!r} of type '{received_type}'.",
            f"Expected {expected}.",
        ),
        how_to_fix=how_to_fix,
        exception=(SimplibsRegexError, TypeError),
        verbose=False,
    )
    assert isinstance(exc, TypeError)
