from typing import Any

from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function
from simplibs.regex.elements._validations import (
    raise_character_class_empty_error,
)
from simplibs.regex.exceptions import SimplibsRegexError


def test_raise_character_class_empty_error_contract(subtests: Any) -> None:
    exc = assert_exception_function(
        subtests,
        raise_character_class_empty_error,
        invalid_params=(),
        exception_type=ParamError,
        error_name="REGEX_CHARACTER_CLASS_EMPTY_ERROR",
        label="items",
        value="()",
        problem=(
            "A character class (`[...]`) cannot be empty.",
            "Python's regex engine requires at least one character or item inside a character class.",
        ),
        expected="At least one valid regex item (e.g., Literal, CharacterType, CharacterRange).",
        how_to_fix=(
            "Provide one or more items to include in the character class.",
            "Example: CharacterClass(Literal('a'), Literal('b'))",
        ),
        exception=(SimplibsRegexError, ValueError),
        verbose=False,
    )
    assert isinstance(exc, ValueError)