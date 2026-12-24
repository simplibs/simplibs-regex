from typing import Any

from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function
from simplibs.regex.elements._validations import (
    raise_character_range_start_after_end_error,
)
from simplibs.regex.exceptions import SimplibsRegexError


def test_raise_character_range_start_after_end_error_contract(subtests: Any) -> None:
    start = "z"
    end = "a"

    exc = assert_exception_function(
        subtests,
        raise_character_range_start_after_end_error,
        invalid_params=(start, end),
        exception_type=ParamError,
        error_name="REGEX_CHARACTER_RANGE_START_AFTER_END_ERROR",
        label="start/end",
        value=f"{start}-{end}",
        problem=(
            f"Character range start ('{start}', ord={ord(start)}) cannot come after end ('{end}', ord={ord(end)}).",
            "The starting character of a range must have a lower or equal ASCII/Unicode code point than the ending character.",
        ),
        expected="A valid ascending range (start <= end).",
        how_to_fix=(
            "Swap the start and end characters so they form an ascending range.",
            f"Example: CharacterRange('{end}', '{start}')",
        ),
        exception=(SimplibsRegexError, ValueError),
        verbose=False,
    )
    assert isinstance(exc, ValueError)