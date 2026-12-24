from typing import Any

from simplibs.regex import Anchor, AnchorKind, END_STRING
from simplibs.regex.testing import assert_pattern


def test_END_STRING(subtests: Any) -> None:
    assert_pattern(
        subtests, END_STRING, "\\Z",
        matches=[""], non_matches=["a"],
        verbose=False,
    )


def test_END_STRING_is_the_right_anchor() -> None:
    assert isinstance(END_STRING, Anchor)
    assert END_STRING.kind is AnchorKind.END_STRING
