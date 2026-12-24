from typing import Any

from simplibs.regex import CharacterType, CharacterTypeKind, NON_WHITESPACE
from simplibs.regex.testing import assert_pattern


def test_NON_WHITESPACE(subtests: Any) -> None:
    assert_pattern(
        subtests, NON_WHITESPACE, "\\S",
        matches=["a", "5", "!"], non_matches=[" ", "\t", "\n"],
        verbose=False,
    )


def test_NON_WHITESPACE_is_the_right_character_type() -> None:
    assert isinstance(NON_WHITESPACE, CharacterType)
    assert NON_WHITESPACE.kind is CharacterTypeKind.NON_WHITESPACE
