from typing import Any

from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function
from simplibs.regex.elements._validations import raise_character_code_invalid_named_value_error
from simplibs.regex.exceptions import SimplibsRegexError


def test_raise_character_code_invalid_named_value_error_contract(subtests: Any) -> None:
    invalid_value = ""
    exc = assert_exception_function(
        subtests,
        raise_character_code_invalid_named_value_error,
        invalid_params=(invalid_value,),
        exception_type=ParamError,
        error_name="REGEX_CHARACTER_CODE_INVALID_NAMED_VALUE_ERROR",
        label="value",
        value=invalid_value,
        problem=(
            f"Invalid named character code value: {invalid_value!r}.",
            "Named character escapes (`\\N{NAME}`) require a non-empty Unicode character name string.",
        ),
        expected="A non-empty string representing a Unicode character name.",
        how_to_fix=(
            "Provide a valid non-empty string for the character name.",
            "Example: CharacterCode(CharacterCodeKind.NAMED, 'BULLET')",
        ),
        exception=(SimplibsRegexError, ValueError),
        verbose=False,
    )
    assert isinstance(exc, ValueError)