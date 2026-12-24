from typing import Any

from simplibs.regex import Anchor, AnchorKind, START, START_STRING, Flag, Literal, RegexPattern
from simplibs.regex.testing import assert_pattern


def test_START(subtests: Any) -> None:
    assert_pattern(
        subtests, START, "^",
        matches=[""], non_matches=["a"],
        verbose=False,
    )


def test_START_is_the_right_anchor() -> None:
    assert isinstance(START, Anchor)
    assert START.kind is AnchorKind.START


def test_START_follows_the_multiline_flag_and_START_STRING_does_not() -> None:
    multiline = frozenset({Flag.MULTILINE})
    assert RegexPattern(START + Literal("b")).search("a\nb") is None
    assert RegexPattern(START + Literal("b"), flags=multiline).search("a\nb") is not None
    assert RegexPattern(START_STRING + Literal("b"), flags=multiline).search("a\nb") is None
