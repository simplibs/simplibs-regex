from typing import Any

from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function
from simplibs.regex.elements._validations import raise_literal_empty_error
from simplibs.regex.exceptions import SimplibsRegexError


def test_raise_literal_empty_error_contract(subtests: Any) -> None:
    exc = assert_exception_function(
        subtests,
        raise_literal_empty_error,
        invalid_params=(),
        exception_type=ParamError,
        error_name="REGEX_LITERAL_EMPTY_ERROR",
        label="text",
        value="",
        problem=(
            "Literal text cannot be an empty string.",
            "An empty literal has no matching behavior and is invalid in regular expression patterns.",
        ),
        expected="A non-empty string (e.g., 'abc', 'x').",
        how_to_fix=(
            "Provide a non-empty string for the Literal element.",
            "Example: Literal('text')",
        ),
        exception=(SimplibsRegexError, ValueError),
        verbose=False,
    )
    assert isinstance(exc, ValueError)