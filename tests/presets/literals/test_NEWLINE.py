from typing import Any

from simplibs.regex import NEWLINE
from simplibs.regex.testing import assert_pattern


def test_NEWLINE(subtests: Any) -> None:
    assert_pattern(
        subtests, NEWLINE, "\\n",
        matches=["\n"], non_matches=["n", "\r"],
        verbose=False,
    )
