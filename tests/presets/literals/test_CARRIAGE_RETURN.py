from typing import Any

from simplibs.regex import CARRIAGE_RETURN
from simplibs.regex.testing import assert_pattern


def test_CARRIAGE_RETURN(subtests: Any) -> None:
    assert_pattern(
        subtests, CARRIAGE_RETURN, "\\r",
        matches=["\r"], non_matches=["\n"],
        verbose=False,
    )
