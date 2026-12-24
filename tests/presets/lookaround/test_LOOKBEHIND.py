from typing import Any

import pytest
from simplibs.exception import ParamError
from simplibs.regex import LOOKBEHIND, DIGIT, Literal, ZERO_OR_MORE
from simplibs.regex.testing import assert_pattern


def test_LOOKBEHIND(subtests: Any) -> None:
    assert_pattern(subtests, LOOKBEHIND(DIGIT), "(?<=\\d)", non_matches=["1"], verbose=False)


def test_LOOKBEHIND_in_context(subtests: Any) -> None:
    node = Literal("a") + LOOKBEHIND(Literal("a")) + Literal("b")
    assert_pattern(
        subtests, node, "a(?<=a)b",
        matches=["ab"], non_matches=["b", "ac"],
        verbose=False,
    )


def test_LOOKBEHIND_refuses_a_variable_length() -> None:
    with pytest.raises(ParamError) as error:
        LOOKBEHIND(ZERO_OR_MORE(DIGIT))
    assert error.value.error_name == "REGEX_LOOKAROUND_VARIABLE_LENGTH_LOOKBEHIND_ERROR"


def test_LOOKBEHIND_accepts_alternatives_of_the_same_length(subtests: Any) -> None:
    node = Literal("cat") + LOOKBEHIND(Literal("cat") | Literal("dog")) + Literal("s")
    assert_pattern(subtests, node, "cat(?<=cat|dog)s", matches=["cats"], non_matches=["cat", "dogs"], verbose=False)
