from typing import Any

from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function
from simplibs.regex.elements._validations import raise_character_code_invalid_kind_error
from simplibs.regex.exceptions import SimplibsRegexError


def test_raise_character_code_invalid_kind_error_contract(subtests: Any) -> None:
    invalid_kind = "invalid"
    exc = assert_exception_function(
        subtests,
        raise_character_code_invalid_kind_error,
        invalid_params=(invalid_kind,),
        exception_type=ParamError,
        error_name="REGEX_CHARACTER_CODE_INVALID_KIND_ERROR",
        label="kind",
        value=invalid_kind,
        problem=(
            f"Invalid character code kind: {invalid_kind!r}.",
            "The kind parameter must be a valid member of the `CharacterCodeKind` enum.",
        ),
        expected="A valid `CharacterCodeKind` instance (e.g., CharacterCodeKind.HEX).",
        how_to_fix=(
            "Provide a valid `CharacterCodeKind` enum member.",
            "Example: CharacterCode(CharacterCodeKind.HEX, 0x41)",
        ),
        exception=(SimplibsRegexError, TypeError),
        verbose=False,
    )
    assert isinstance(exc, TypeError)