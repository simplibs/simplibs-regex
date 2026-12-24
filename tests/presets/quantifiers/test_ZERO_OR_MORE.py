from typing import Any

from simplibs.regex import ZERO_OR_MORE, Literal, RepeatMode
from simplibs.regex.testing import assert_pattern


A = Literal("a")


def test_ZERO_OR_MORE(subtests: Any) -> None:
    assert_pattern(
        subtests, ZERO_OR_MORE(A), "a*",
        matches=["", "a", "aaa"], non_matches=["b", "ab"],
        verbose=False,
    )


def test_ZERO_OR_MORE_renders_the_lazy_and_possessive_modes(subtests: Any) -> None:
    assert_pattern(subtests, ZERO_OR_MORE(A, mode=RepeatMode.LAZY), "a*?", verbose=False)
    assert_pattern(subtests, ZERO_OR_MORE(A, mode=RepeatMode.POSSESSIVE), "a*+", verbose=False)
