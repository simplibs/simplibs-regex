from typing import Any

import pytest
from simplibs.exception import ParamError
from simplibs.regex import NEGATIVE_LOOKBEHIND, DIGIT, Literal, ZERO_OR_MORE
from simplibs.regex.testing import assert_pattern


def test_NEGATIVE_LOOKBEHIND(subtests: Any) -> None:
    assert_pattern(subtests, NEGATIVE_LOOKBEHIND(DIGIT), "(?<!\\d)", non_matches=["1"], verbose=False)


def test_NEGATIVE_LOOKBEHIND_in_context(subtests: Any) -> None:
    node = (Literal("a") | Literal("b")) + NEGATIVE_LOOKBEHIND(Literal("b")) + Literal("c")
    assert_pattern(
        subtests, node, "(?:a|b)(?<!b)c",
        matches=["ac"], non_matches=["bc", "c"],
        verbose=False,
    )


def test_NEGATIVE_LOOKBEHIND_refuses_a_variable_length() -> None:
    with pytest.raises(ParamError) as error:
        NEGATIVE_LOOKBEHIND(ZERO_OR_MORE(DIGIT))
    assert error.value.error_name == "REGEX_LOOKAROUND_VARIABLE_LENGTH_LOOKBEHIND_ERROR"
