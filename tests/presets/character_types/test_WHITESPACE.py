from typing import Any

from simplibs.regex import CharacterType, CharacterTypeKind, WHITESPACE
from simplibs.regex.testing import assert_pattern


def test_WHITESPACE(subtests: Any) -> None:
    assert_pattern(
        subtests, WHITESPACE, "\\s",
        matches=[" ", "\t", "\n"], non_matches=["a", "5"],
        verbose=False,
    )


def test_WHITESPACE_is_the_right_character_type() -> None:
    assert isinstance(WHITESPACE, CharacterType)
    assert WHITESPACE.kind is CharacterTypeKind.WHITESPACE
