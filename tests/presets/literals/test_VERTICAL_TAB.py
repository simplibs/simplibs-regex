from typing import Any

from simplibs.regex import VERTICAL_TAB
from simplibs.regex.testing import assert_pattern


def test_VERTICAL_TAB(subtests: Any) -> None:
    assert_pattern(
        subtests, VERTICAL_TAB, "\\v",
        matches=["\x0b"], non_matches=["v"],
        verbose=False,
    )
