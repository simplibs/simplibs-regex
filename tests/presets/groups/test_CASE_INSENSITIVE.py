from typing import Any

from simplibs.regex import CASE_INSENSITIVE, Flag, Literal, RegexPattern
from simplibs.regex.testing import assert_pattern


def test_CASE_INSENSITIVE(subtests: Any) -> None:
    assert_pattern(
        subtests, CASE_INSENSITIVE(Literal("ab")), "(?i:ab)",
        matches=["ab", "AB", "aB"], non_matches=["a", "abc"],
        verbose=False,
    )


def test_CASE_INSENSITIVE_is_a_non_capturing_flag_group() -> None:
    node = CASE_INSENSITIVE(Literal("ab"))
    assert node.flags == frozenset({Flag.IGNORECASE})
    assert RegexPattern(node).compiled.groups == 0
