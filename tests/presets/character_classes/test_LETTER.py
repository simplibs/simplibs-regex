from typing import Any

from simplibs.regex import LETTER
from simplibs.regex.testing import assert_pattern


def test_LETTER(subtests: Any) -> None:
    assert_pattern(
        subtests, LETTER, "[a-zA-Z]",
        matches=["a", "Z"], non_matches=["5", "_", "é"],
        verbose=False,
    )
