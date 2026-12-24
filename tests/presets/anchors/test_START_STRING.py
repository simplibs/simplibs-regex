from typing import Any

from simplibs.regex import Anchor, AnchorKind, START_STRING
from simplibs.regex.testing import assert_pattern


def test_START_STRING(subtests: Any) -> None:
    assert_pattern(
        subtests, START_STRING, "\\A",
        matches=[""], non_matches=["a"],
        verbose=False,
    )


def test_START_STRING_is_the_right_anchor() -> None:
    assert isinstance(START_STRING, Anchor)
    assert START_STRING.kind is AnchorKind.START_STRING
