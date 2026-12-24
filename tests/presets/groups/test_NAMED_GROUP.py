from typing import Any

from simplibs.regex import NAMED_GROUP, DIGIT, Literal, RegexPattern
from simplibs.regex.testing import assert_pattern


def test_NAMED_GROUP(subtests: Any) -> None:
    assert_pattern(
        subtests, NAMED_GROUP(DIGIT, "code"), "(?P<code>\\d)",
        matches=["5"], non_matches=["a"],
        verbose=False,
    )


def test_NAMED_GROUP_captures_under_its_name() -> None:
    assert NAMED_GROUP(DIGIT, "code").name == "code"
    match = RegexPattern(Literal("a") + NAMED_GROUP(DIGIT, "code")).search("a5")
    assert match is not None and match.group("code") == "5"
