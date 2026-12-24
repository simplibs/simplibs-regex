from typing import Any

from simplibs.regex import LOWERCASE_LETTER
from simplibs.regex.testing import assert_pattern


def test_LOWERCASE_LETTER(subtests: Any) -> None:
    assert_pattern(
        subtests, LOWERCASE_LETTER, "[a-z]",
        matches=["a", "z"], non_matches=["A", "5", "é", "ab"],
        verbose=False,
    )
