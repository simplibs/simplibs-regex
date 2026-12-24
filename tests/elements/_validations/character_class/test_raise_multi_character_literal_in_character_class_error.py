from typing import Any

from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function
from simplibs.regex.elements._validations import (
    raise_multi_character_literal_in_character_class_error,
)
from simplibs.regex.exceptions import SimplibsRegexError


def test_raise_multi_character_literal_in_character_class_error_contract(subtests: Any) -> None:
    invalid_text = "abc"

    exc = assert_exception_function(
        subtests,
        raise_multi_character_literal_in_character_class_error,
        invalid_params=(invalid_text,),
        exception_type=ParamError,
        error_name="REGEX_CHARACTER_CLASS_MULTI_CHARACTER_LITERAL_ERROR",
        label="items",
        value=invalid_text,
        problem=(
            f"Literal text '{invalid_text}' has length {len(invalid_text)}, but character classes only accept single-character literals.",
            "A character class matches a single character from a set; multi-character strings cannot be direct members.",
        ),
        expected="A single-character Literal (e.g., Literal('a')).",
        how_to_fix=(
            "Pass single-character Literals or split the string into individual characters.",
            "Example: CharacterClass(Literal('a'), Literal('b'))",
        ),
        exception=(SimplibsRegexError, ValueError),
        verbose=False,
    )
    assert isinstance(exc, ValueError)