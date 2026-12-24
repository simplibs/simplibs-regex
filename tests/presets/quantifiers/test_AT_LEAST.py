from typing import Any

from simplibs.regex import AT_LEAST, Literal, RepeatMode
from simplibs.regex.testing import assert_pattern


A = Literal("a")


def test_AT_LEAST(subtests: Any) -> None:
    assert_pattern(
        subtests, AT_LEAST(A, 2), "a{2,}",
        matches=["aa", "aaaaa"], non_matches=["", "a"],
        verbose=False,
    )


def test_AT_LEAST_renders_the_lazy_and_possessive_modes(subtests: Any) -> None:
    assert_pattern(subtests, AT_LEAST(A, 2, mode=RepeatMode.LAZY), "a{2,}?", verbose=False)
    assert_pattern(subtests, AT_LEAST(A, 2, mode=RepeatMode.POSSESSIVE), "a{2,}+", verbose=False)
