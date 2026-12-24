from typing import Any

import pytest
from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function
from simplibs.regex.elements._validations import (
    raise_character_range_invalid_boundary_error,
)
from simplibs.regex.exceptions import SimplibsRegexError


@pytest.mark.parametrize(
    "name, invalid_val",
    [
        ("start", "abc"),
        ("end", ""),
    ],
)
def test_raise_character_range_invalid_boundary_error_contract(
    subtests: Any,
    name: str,
    invalid_val: str,
) -> None:
    received_type = type(invalid_val).__name__

    exc = assert_exception_function(
        subtests,
        raise_character_range_invalid_boundary_error,
        invalid_params=(name, invalid_val),
        exception_type=ParamError,
        error_name="REGEX_CHARACTER_RANGE_INVALID_BOUNDARY_ERROR",
        label=name,
        value=invalid_val,
        problem=(
            f"Character range boundary '{name}' must be a single-character string, but received value {invalid_val!r} of type '{received_type}'.",
            "Character ranges (`a-z`) can only span between individual single characters.",
        ),
        expected="A single-character string (e.g., 'a', 'Z', '0').",
        how_to_fix=(
            f"Provide a single character for the `{name}` boundary.",
            "Example: CharacterRange('a', 'z')",
        ),
        exception=(SimplibsRegexError, ValueError),
        verbose=False,
    )
    assert isinstance(exc, ValueError)