from typing import Any

from simplibs.regex import ATOMIC_GROUP, DIGIT, Literal, ONE_OR_MORE, RegexPattern
from simplibs.regex.testing import assert_pattern


def test_ATOMIC_GROUP(subtests: Any) -> None:
    assert_pattern(
        subtests, ATOMIC_GROUP(DIGIT), "(?>\\d)",
        matches=["5"], non_matches=["a", "55"],
        verbose=False,
    )


def test_ATOMIC_GROUP_sets_atomic() -> None:
    assert ATOMIC_GROUP(DIGIT).atomic is True


def test_ATOMIC_GROUP_does_not_backtrack() -> None:
    atomic = ATOMIC_GROUP(ONE_OR_MORE(Literal("a"))) + Literal("a")
    plain = ONE_OR_MORE(Literal("a")) + Literal("a")
    assert RegexPattern(atomic).fullmatch("aaa") is None
    assert RegexPattern(plain).fullmatch("aaa") is not None
