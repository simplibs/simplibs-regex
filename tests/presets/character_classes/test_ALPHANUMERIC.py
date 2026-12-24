from typing import Any

from simplibs.regex import ALPHANUMERIC
from simplibs.regex.testing import assert_pattern


def test_ALPHANUMERIC(subtests: Any) -> None:
    assert_pattern(
        subtests, ALPHANUMERIC, "[a-zA-Z0-9]",
        matches=["a", "Z", "5"], non_matches=["_", "-", "é", "٣"],
        verbose=False,
    )
