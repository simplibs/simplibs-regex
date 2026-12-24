from typing import Any

from simplibs.regex import UPPERCASE_LETTER
from simplibs.regex.testing import assert_pattern


def test_UPPERCASE_LETTER(subtests: Any) -> None:
    assert_pattern(
        subtests, UPPERCASE_LETTER, "[A-Z]",
        matches=["A", "Z"], non_matches=["a", "5", "É"],
        verbose=False,
    )
