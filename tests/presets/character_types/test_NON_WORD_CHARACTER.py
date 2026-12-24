from typing import Any

from simplibs.regex import CharacterType, CharacterTypeKind, NON_WORD_CHARACTER
from simplibs.regex.testing import assert_pattern


def test_NON_WORD_CHARACTER(subtests: Any) -> None:
    assert_pattern(
        subtests, NON_WORD_CHARACTER, "\\W",
        matches=[" ", "-", "!"], non_matches=["a", "5", "_"],
        verbose=False,
    )


def test_NON_WORD_CHARACTER_is_the_right_character_type() -> None:
    assert isinstance(NON_WORD_CHARACTER, CharacterType)
    assert NON_WORD_CHARACTER.kind is CharacterTypeKind.NON_WORD_CHARACTER
