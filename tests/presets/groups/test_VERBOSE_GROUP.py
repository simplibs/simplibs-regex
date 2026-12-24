from typing import Any

from simplibs.regex import VERBOSE_GROUP, Flag, Literal, RegexPattern
from simplibs.regex.testing import assert_pattern


def test_VERBOSE_GROUP(subtests: Any) -> None:
    assert_pattern(
        subtests, VERBOSE_GROUP(Literal("a b")), "(?x:a\\ b)",
        matches=["a b"], non_matches=["ab", "a  b"],
        verbose=False,
    )


def test_VERBOSE_GROUP_is_a_non_capturing_flag_group() -> None:
    node = VERBOSE_GROUP(Literal("a b"))
    assert node.flags == frozenset({Flag.VERBOSE})
    assert RegexPattern(node).compiled.groups == 0
