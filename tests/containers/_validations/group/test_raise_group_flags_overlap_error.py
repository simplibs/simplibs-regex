from typing import Any

from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function
from simplibs.regex.containers._validations import (
    raise_group_flags_overlap_error,
)
from simplibs.regex.flags.Flag import Flag
from simplibs.regex.exceptions import SimplibsRegexError


def test_raise_group_flags_overlap_error_contract(subtests: Any) -> None:
    overlapping_flags = frozenset({Flag.IGNORECASE})
    formatted_flags = "IGNORECASE"

    exc = assert_exception_function(
        subtests,
        raise_group_flags_overlap_error,
        invalid_params=(overlapping_flags,),
        exception_type=ParamError,
        error_name="REGEX_GROUP_FLAGS_OVERLAP_ERROR",
        label="flags and flags_off",
        value=formatted_flags,
        problem=(
            f"The following flags appear in both `flags` and `flags_off`: {formatted_flags}.",
            "A flag cannot be simultaneously turned on and off in the same group scope.",
        ),
        expected="Disjoint sets for `flags` and `flags_off`.",
        how_to_fix=(
            f"Remove the conflicting flags ({formatted_flags}) from either `flags` or `flags_off`.",
            "Example: Group(inner, capturing=False, flags={Flag.IGNORECASE}, flags_off={Flag.MULTILINE})",
        ),
        exception=(SimplibsRegexError, ValueError),
        verbose=False,
    )
    assert isinstance(exc, ValueError)