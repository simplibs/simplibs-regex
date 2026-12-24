from typing import Any

from simplibs.regex import LOOKAHEAD, DIGIT, Literal
from simplibs.regex.testing import assert_pattern


def test_LOOKAHEAD(subtests: Any) -> None:
    assert_pattern(subtests, LOOKAHEAD(DIGIT), "(?=\\d)", non_matches=["1"], verbose=False)


def test_LOOKAHEAD_in_context(subtests: Any) -> None:
    node = Literal("a") + LOOKAHEAD(Literal("b")) + Literal("b")
    assert_pattern(
        subtests, node, "a(?=b)b",
        matches=["ab"], non_matches=["ac", "a"],
        verbose=False,
    )
