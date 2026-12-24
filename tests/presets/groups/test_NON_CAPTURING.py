from typing import Any

from simplibs.regex import NON_CAPTURING, Literal, RegexPattern
from simplibs.regex.testing import assert_pattern


def test_NON_CAPTURING(subtests: Any) -> None:
    assert_pattern(
        subtests, NON_CAPTURING(Literal("ab")), "(?:ab)",
        matches=["ab"], non_matches=["a", "abab"],
        verbose=False,
    )


def test_NON_CAPTURING_adds_no_capture() -> None:
    node = NON_CAPTURING(Literal("ab"))
    assert node.capturing is False
    assert RegexPattern(node).compiled.groups == 0
