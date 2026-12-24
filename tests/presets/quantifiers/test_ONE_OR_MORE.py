from typing import Any

from simplibs.regex import ONE_OR_MORE, Literal, RepeatMode, RegexPattern
from simplibs.regex.testing import assert_pattern


A = Literal("a")


def test_ONE_OR_MORE(subtests: Any) -> None:
    assert_pattern(
        subtests, ONE_OR_MORE(A), "a+",
        matches=["a", "aaa"], non_matches=["", "b"],
        verbose=False,
    )


def test_ONE_OR_MORE_renders_the_lazy_and_possessive_modes(subtests: Any) -> None:
    assert_pattern(subtests, ONE_OR_MORE(A, mode=RepeatMode.LAZY), "a+?", verbose=False)
    assert_pattern(subtests, ONE_OR_MORE(A, mode=RepeatMode.POSSESSIVE), "a++", verbose=False)


def test_ONE_OR_MORE_lazy_takes_the_shortest_match() -> None:
    greedy = RegexPattern(ONE_OR_MORE(A)).search("aaa")
    lazy = RegexPattern(ONE_OR_MORE(A, mode=RepeatMode.LAZY)).search("aaa")
    assert greedy is not None and greedy.group() == "aaa"
    assert lazy is not None and lazy.group() == "a"


def test_ONE_OR_MORE_possessive_never_gives_back() -> None:
    greedy = RegexPattern(ONE_OR_MORE(A) + A)
    possessive = RegexPattern(ONE_OR_MORE(A, mode=RepeatMode.POSSESSIVE) + A)
    assert greedy.search("aaa") is not None
    assert possessive.search("aaa") is None
