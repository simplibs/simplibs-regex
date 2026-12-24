from typing import Any

from simplibs.regex import TAB
from simplibs.regex.testing import assert_pattern


def test_TAB(subtests: Any) -> None:
    assert_pattern(
        subtests, TAB, "\\t",
        matches=["\t"], non_matches=["t", "\\t", " "],
        verbose=False,
    )
