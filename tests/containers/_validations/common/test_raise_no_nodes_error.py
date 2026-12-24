from typing import Any

import pytest

from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function
from simplibs.regex.containers._validations import (
    raise_no_nodes_error,
)
from simplibs.regex.exceptions import SimplibsRegexError


@pytest.mark.parametrize(
    "caller_name",
    [
        "Alternation",
        "Sequence",
    ],
)
def test_raise_no_nodes_error_contract(
    subtests: Any,
    caller_name: str,
) -> None:

    exc = assert_exception_function(
        subtests,
        raise_no_nodes_error,
        invalid_params=(caller_name,),
        exception_type=ParamError,
        error_name="REGEX_CONTAINER_NO_NODES_ERROR",
        label="nodes",
        expected="at least one Regex node",
        value=None,
        problem=(
            f"Container {caller_name}() was called with zero nodes.",
            "At least one Regex instance is required to construct a valid container.",
        ),
        how_to_fix=(
            f"Provide one or more Regex nodes when instantiating {caller_name}().",
            f"Example: {caller_name}(Literal('a'), Literal('b'))",
        ),
        exception=(SimplibsRegexError, ValueError),
        verbose=False,
    )
    assert isinstance(exc, ValueError)