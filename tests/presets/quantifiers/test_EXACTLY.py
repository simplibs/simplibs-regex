from typing import Any

from simplibs.regex import EXACTLY, Literal
from simplibs.regex.testing import assert_pattern


A = Literal("a")


def test_EXACTLY(subtests: Any) -> None:
    assert_pattern(
        subtests, EXACTLY(A, 3), "a{3}",
        matches=["aaa"], non_matches=["aa", "aaaa"],
        verbose=False,
    )
