from typing import Any

from simplibs.regex import CharacterType, CharacterTypeKind, NON_DIGIT
from simplibs.regex.testing import assert_pattern


def test_NON_DIGIT(subtests: Any) -> None:
    assert_pattern(
        subtests, NON_DIGIT, "\\D",
        matches=["a", " ", "-"], non_matches=["5"],
        verbose=False,
    )


def test_NON_DIGIT_is_the_right_character_type() -> None:
    assert isinstance(NON_DIGIT, CharacterType)
    assert NON_DIGIT.kind is CharacterTypeKind.NON_DIGIT
