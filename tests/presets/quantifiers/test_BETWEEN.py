from typing import Any

from simplibs.regex import BETWEEN, Literal, RepeatMode
from simplibs.regex.testing import assert_pattern


A = Literal("a")


def test_BETWEEN(subtests: Any) -> None:
    assert_pattern(
        subtests, BETWEEN(A, 2, 4), "a{2,4}",
        matches=["aa", "aaa", "aaaa"], non_matches=["a", "aaaaa"],
        verbose=False,
    )


def test_BETWEEN_renders_the_lazy_and_possessive_modes(subtests: Any) -> None:
    assert_pattern(subtests, BETWEEN(A, 2, 4, mode=RepeatMode.LAZY), "a{2,4}?", verbose=False)
    assert_pattern(subtests, BETWEEN(A, 2, 4, mode=RepeatMode.POSSESSIVE), "a{2,4}+", verbose=False)
