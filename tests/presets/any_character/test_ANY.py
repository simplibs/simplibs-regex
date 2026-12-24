from typing import Any

import pytest
from simplibs.exception import ParamError
from simplibs.regex import ANY, AnyCharacter, CharacterClass, Flag
from simplibs.regex.testing import assert_pattern


def test_ANY(subtests: Any) -> None:
    assert_pattern(
        subtests, ANY, ".",
        matches=["a", "5", " ", "!", "\t"], non_matches=["\n", "", "ab"],
        verbose=False,
    )


def test_ANY_is_an_any_character() -> None:
    assert isinstance(ANY, AnyCharacter)


def test_ANY_matches_a_newline_with_DOTALL(subtests: Any) -> None:
    assert_pattern(
        subtests, ANY, ".",
        matches=["a", "\n"], non_matches=["ab"],
        flags=frozenset({Flag.DOTALL}),
        verbose=False,
    )


def test_ANY_is_refused_in_a_character_class() -> None:
    with pytest.raises(ParamError) as error:
        CharacterClass(ANY)
    assert error.value.error_name == "REGEX_CHARACTER_CLASS_ITEM_NOT_ALLOWED_ERROR"
