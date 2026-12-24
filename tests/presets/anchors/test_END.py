from typing import Any

from simplibs.regex import Anchor, AnchorKind, END, END_STRING, Literal, RegexPattern
from simplibs.regex.testing import assert_pattern


def test_END(subtests: Any) -> None:
    assert_pattern(
        subtests, END, "$",
        matches=[""], non_matches=["a"],
        verbose=False,
    )


def test_END_is_the_right_anchor() -> None:
    assert isinstance(END, Anchor)
    assert END.kind is AnchorKind.END


def test_END_tolerates_one_trailing_newline_and_END_STRING_does_not() -> None:
    assert RegexPattern(Literal("a") + END).search("a\n") is not None
    assert RegexPattern(Literal("a") + END_STRING).search("a\n") is None
