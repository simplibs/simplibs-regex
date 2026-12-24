from typing import Any

from simplibs.regex import Anchor, AnchorKind, WORD_BOUNDARY
from simplibs.regex.testing import assert_pattern


def test_WORD_BOUNDARY(subtests: Any) -> None:
    assert_pattern(
        subtests, WORD_BOUNDARY, "\\b",
        matches=[], non_matches=["a"],
        verbose=False,
    )


def test_WORD_BOUNDARY_is_the_right_anchor() -> None:
    assert isinstance(WORD_BOUNDARY, Anchor)
    assert WORD_BOUNDARY.kind is AnchorKind.WORD_BOUNDARY
