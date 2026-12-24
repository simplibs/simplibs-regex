from typing import Any

from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function
from simplibs.regex.elements._validations import raise_group_reference_invalid_identifier_error
from simplibs.regex.exceptions import SimplibsRegexError


def test_raise_group_reference_invalid_identifier_error_contract(subtests: Any) -> None:
    invalid_value = "123-invalid"
    exc = assert_exception_function(
        subtests,
        raise_group_reference_invalid_identifier_error,
        invalid_params=(invalid_value,),
        exception_type=ParamError,
        error_name="REGEX_GROUP_REFERENCE_INVALID_IDENTIFIER_ERROR",
        label="id_or_name",
        value=invalid_value,
        problem=(
            f"Named group reference '{invalid_value}' is not a valid identifier.",
            "Group names must be valid Python identifiers (alphanumeric characters and underscores, not starting with a digit).",
        ),
        expected="A valid identifier string representing a named group.",
        how_to_fix=(
            "Provide a valid identifier string for the group name.",
            "Example: GroupReference('user_id')",
        ),
        exception=(SimplibsRegexError, ValueError),
        verbose=False,
    )
    assert isinstance(exc, ValueError)