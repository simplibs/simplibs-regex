from typing import Any

from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function
from simplibs.regex.elements._validations import (
    raise_character_range_no_standalone_pattern_error,
)
from simplibs.regex.exceptions import SimplibsRegexError


def test_raise_character_range_no_standalone_pattern_error_contract(subtests: Any) -> None:
    exc = assert_exception_function(
        subtests,
        raise_character_range_no_standalone_pattern_error,
        invalid_params=(),
        exception_type=ParamError,
        error_name="REGEX_CHARACTER_RANGE_NO_STANDALONE_PATTERN_ERROR",
        label="CharacterRange",
        value="CharacterRange",
        problem=(
            "CharacterRange cannot be compiled as a standalone pattern.",
            "A character range (like 'a-z') only has meaning inside a CharacterClass `[...]`.",
        ),
        expected="CharacterRange nested within a CharacterClass.",
        how_to_fix=(
            "Wrap the CharacterRange inside a CharacterClass.",
            "Example: CharacterClass(CharacterRange('a', 'z'))",
        ),
        exception=(SimplibsRegexError, ValueError),
        verbose=False,
    )
    assert isinstance(exc, ValueError)