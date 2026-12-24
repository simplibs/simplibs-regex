from typing import Any

from simplibs.regex import FORM_FEED
from simplibs.regex.testing import assert_pattern


def test_FORM_FEED(subtests: Any) -> None:
    assert_pattern(
        subtests, FORM_FEED, "\\f",
        matches=["\x0c"], non_matches=[" "],
        verbose=False,
    )
