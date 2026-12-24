from typing import Any

from simplibs.regex import NEGATIVE_LOOKAHEAD, DIGIT, Literal
from simplibs.regex.testing import assert_pattern


def test_NEGATIVE_LOOKAHEAD(subtests: Any) -> None:
    assert_pattern(subtests, NEGATIVE_LOOKAHEAD(DIGIT), "(?!\\d)", non_matches=["1"], verbose=False)


def test_NEGATIVE_LOOKAHEAD_in_context(subtests: Any) -> None:
    node = Literal("a") + NEGATIVE_LOOKAHEAD(Literal("b")) + Literal("c")
    assert_pattern(
        subtests, node, "a(?!b)c",
        matches=["ac"], non_matches=["abc", "a"],
        verbose=False,
    )
