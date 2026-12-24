from typing import Any

from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function
from simplibs.regex.elements._validations import raise_literal_not_single_char_error
from simplibs.regex.exceptions import SimplibsRegexError


def test_raise_literal_not_single_char_error_contract(subtests: Any) -> None:
    invalid_text = "ab"

    exc = assert_exception_function(
        subtests,
        raise_literal_not_single_char_error,
        invalid_params=(invalid_text,),
        exception_type=ParamError,
        error_name="REGEX_LITERAL_NOT_SINGLE_CHAR_ERROR",
        label="text",
        value=invalid_text,
        problem=(
            f"Literal text '{invalid_text}' has length {len(invalid_text)}, but character classes require single-character fragments.",
            "Multi-character literals cannot be rendered directly inside character class brackets (`[...]`).",
        ),
        expected="A single-character literal (e.g., Literal('a')).",
        how_to_fix=(
            "Ensure the literal contains only one character when used inside a CharacterClass.",
            "Example: CharacterClass(Literal('a'))",
        ),
        exception=(SimplibsRegexError, ValueError),
        verbose=False,
    )
    assert isinstance(exc, ValueError)