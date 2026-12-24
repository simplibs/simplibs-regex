from typing import Any

from simplibs.regex import Anchor, AnchorKind, NON_WORD_BOUNDARY
from simplibs.regex.testing import assert_pattern


def test_NON_WORD_BOUNDARY(subtests: Any) -> None:
    assert_pattern(
        subtests, NON_WORD_BOUNDARY, "\\B",
        matches=[], non_matches=["a"],
        verbose=False,
    )


def test_NON_WORD_BOUNDARY_is_the_right_anchor() -> None:
    assert isinstance(NON_WORD_BOUNDARY, Anchor)
    assert NON_WORD_BOUNDARY.kind is AnchorKind.NON_WORD_BOUNDARY
