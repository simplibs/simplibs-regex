from typing import Any

from simplibs.regex import BELL
from simplibs.regex.testing import assert_pattern


def test_BELL(subtests: Any) -> None:
    assert_pattern(
        subtests, BELL, "\\a",
        matches=["\x07"], non_matches=["a"],
        verbose=False,
    )
