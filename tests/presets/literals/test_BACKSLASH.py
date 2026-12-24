from typing import Any

from simplibs.regex import BACKSLASH
from simplibs.regex.testing import assert_pattern


def test_BACKSLASH(subtests: Any) -> None:
    assert_pattern(
        subtests, BACKSLASH, "\\\\",
        matches=["\\"], non_matches=["/", "\\\\"],
        verbose=False,
    )
