from typing import Any

from simplibs.regex import CharacterType, CharacterTypeKind, DIGIT, Flag
from simplibs.regex.testing import assert_pattern


def test_DIGIT(subtests: Any) -> None:
    assert_pattern(
        subtests, DIGIT, "\\d",
        matches=["0", "5"], non_matches=["a", " ", "55"],
        verbose=False,
    )


def test_DIGIT_is_the_right_character_type() -> None:
    assert isinstance(DIGIT, CharacterType)
    assert DIGIT.kind is CharacterTypeKind.DIGIT


def test_DIGIT_matches_other_digits_unless_ASCII(subtests: Any) -> None:
    assert_pattern(subtests, DIGIT, "\\d", matches=["5", "٣"], non_matches=["a"], verbose=False)
    assert_pattern(
        subtests, DIGIT, "\\d",
        matches=["5"], non_matches=["٣"],
        flags=frozenset({Flag.ASCII}),
        verbose=False,
    )
