from typing import Any

from simplibs.regex import HEX_DIGIT
from simplibs.regex.testing import assert_pattern


def test_HEX_DIGIT(subtests: Any) -> None:
    assert_pattern(
        subtests, HEX_DIGIT, "[0-9a-fA-F]",
        matches=["0", "9", "a", "F"], non_matches=["g", "G", "-", "٣"],
        verbose=False,
    )
