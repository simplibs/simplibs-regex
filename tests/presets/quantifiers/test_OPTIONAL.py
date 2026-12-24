from typing import Any

from simplibs.regex import OPTIONAL, Literal
from simplibs.regex.testing import assert_pattern


A = Literal("a")


def test_OPTIONAL(subtests: Any) -> None:
    assert_pattern(
        subtests, OPTIONAL(A), "a?",
        matches=["", "a"], non_matches=["aa", "b"],
        verbose=False,
    )
