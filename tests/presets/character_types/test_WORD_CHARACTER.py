from typing import Any

from simplibs.regex import CharacterType, CharacterTypeKind, WORD_CHARACTER
from simplibs.regex.testing import assert_pattern


def test_WORD_CHARACTER(subtests: Any) -> None:
    assert_pattern(
        subtests, WORD_CHARACTER, "\\w",
        matches=["a", "Z", "9", "_"], non_matches=[" ", "-", "!"],
        verbose=False,
    )


def test_WORD_CHARACTER_is_the_right_character_type() -> None:
    assert isinstance(WORD_CHARACTER, CharacterType)
    assert WORD_CHARACTER.kind is CharacterTypeKind.WORD_CHARACTER
