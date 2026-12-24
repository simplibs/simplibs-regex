from typing import Any

from simplibs.regex import WITH_FLAGS, ANY, DIGIT, Flag, RegexPattern
from simplibs.regex.testing import assert_pattern


def test_WITH_FLAGS(subtests: Any) -> None:
    assert_pattern(
        subtests, WITH_FLAGS(DIGIT, Flag.MULTILINE, Flag.DOTALL), "(?ms:\\d)",
        matches=["5"], non_matches=["a"],
        verbose=False,
    )


def test_WITH_FLAGS_DOTALL_lets_ANY_match_a_newline(subtests: Any) -> None:
    assert_pattern(subtests, WITH_FLAGS(ANY, Flag.DOTALL), "(?s:.)", matches=["\n", "a"], non_matches=["ab"], verbose=False)


def test_WITH_FLAGS_orders_the_letters_alphabetically() -> None:
    node = WITH_FLAGS(DIGIT, Flag.DOTALL, Flag.MULTILINE)
    assert node.flags == frozenset({Flag.DOTALL, Flag.MULTILINE})
    assert node.to_pattern() == "(?ms:\\d)"


def test_WITH_FLAGS_is_non_capturing() -> None:
    assert RegexPattern(WITH_FLAGS(DIGIT, Flag.DOTALL)).compiled.groups == 0
