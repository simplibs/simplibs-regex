from typing import Any

from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function
from simplibs.regex import DIGIT, SimplibsRegexError
from simplibs.regex.base_class._validations import raise_node_immutable_error


def test_raise_node_immutable_error_contract(subtests: Any) -> None:
    exc = assert_exception_function(
        subtests,
        raise_node_immutable_error,
        invalid_params=(DIGIT, "kind"),
        exception_type=ParamError,
        error_name="REGEX_NODE_IMMUTABLE_ERROR",
        label="kind",
        expected="a node that stays unchanged after construction",
        value="CharacterType",
        problem=(
            "Attribute 'kind' of a CharacterType node cannot be changed or deleted.",
            "Nodes are shared between patterns (presets are single objects), so a change would reach all of them.",
        ),
        how_to_fix="Build a new node with the values you need.",
        exception=(SimplibsRegexError, AttributeError),
        verbose=False,
    )
    assert isinstance(exc, AttributeError)
