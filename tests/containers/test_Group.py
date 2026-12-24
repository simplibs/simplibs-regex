from typing import Any

import pytest
from simplibs.exception import ParamError
from simplibs.regex.base_class.Regex import Regex
from simplibs.regex.containers.Group import Group
from simplibs.regex.flags.Flag import Flag
from simplibs.regex import DIGIT


class DummyNode(Regex):
    def __init__(self, pattern: str, fixed_len: int | None = None):
        self._pattern = pattern
        self._fixed_len = fixed_len

    def to_pattern(self) -> str:
        return self._pattern

    def fixed_length(self) -> int | None:
        return self._fixed_len


def test_group_validation() -> None:
    inner = DummyNode("a")

    # Invalid inner
    with pytest.raises(ParamError) as error:
        Group("not-regex")  # type: ignore
    assert error.value.error_name == "REGEX_PARAM_INVALID_TYPE_ERROR"
    assert error.value.label == "inner"

    # Invalid group name
    with pytest.raises(ParamError) as error:
        Group(inner, name="123invalid")
    assert error.value.error_name == "REGEX_PARAM_NOT_IDENTIFIER_ERROR"
    assert error.value.label == "name"

    # Conflicts: atomic and name
    with pytest.raises(ParamError) as error:
        Group(inner, atomic=True, name="test")
    assert error.value.error_name == "REGEX_GROUP_ATOMIC_AND_NAME_CONFLICT_ERROR"

    # Conflicts: atomic and flags
    with pytest.raises(ParamError) as error:
        Group(inner, atomic=True, flags={Flag.IGNORECASE})
    assert error.value.error_name == "REGEX_GROUP_ATOMIC_AND_FLAGS_CONFLICT_ERROR"

    # Conflicts: name and flags
    with pytest.raises(ParamError) as error:
        Group(inner, name="test", flags={Flag.IGNORECASE})
    assert error.value.error_name == "REGEX_GROUP_NAME_AND_FLAGS_CONFLICT_ERROR"

    # Conflicts: name requires capturing
    with pytest.raises(ParamError) as error:
        Group(inner, name="test", capturing=False)
    assert error.value.error_name == "REGEX_GROUP_NAME_REQUIRES_CAPTURING_ERROR"

    # Conflicts: flags require non-capturing
    with pytest.raises(ParamError) as error:
        Group(inner, flags={Flag.IGNORECASE}, capturing=True)
    assert error.value.error_name == "REGEX_GROUP_FLAGS_REQUIRE_NON_CAPTURING_ERROR"

    # Conflicts: flags_off counts as scoped flags, so it needs a non-capturing group
    with pytest.raises(ParamError) as error:
        Group(inner, flags_off={Flag.IGNORECASE})
    assert error.value.error_name == "REGEX_GROUP_FLAGS_REQUIRE_NON_CAPTURING_ERROR"


def test_group_patterns() -> None:
    inner = DummyNode("abc")

    assert Group(inner).to_pattern() == "(abc)"
    assert Group(inner, capturing=False).to_pattern() == "(?:abc)"
    assert Group(inner, name="my_group").to_pattern() == "(?P<my_group>abc)"
    assert Group(inner, atomic=True).to_pattern() == "(?>abc)"
    assert Group(inner, flags={Flag.IGNORECASE, Flag.DOTALL}, capturing=False).to_pattern() == "(?is:abc)"
    assert Group(inner, flags={Flag.IGNORECASE}, flags_off={Flag.MULTILINE}, capturing=False).to_pattern() == "(?i-m:abc)"
    assert Group(inner, flags_off={Flag.MULTILINE}, capturing=False).to_pattern() == "(?-m:abc)"

def test_group_fixed_length() -> None:
    inner = DummyNode("abc", fixed_len=3)
    group = Group(inner)
    assert group.fixed_length() == 3


@pytest.mark.parametrize(
    ("kwargs", "error_name", "label"),
    [
        ({"capturing": "no"}, "REGEX_PARAM_INVALID_TYPE_ERROR", "capturing"),
        ({"atomic": "no"}, "REGEX_PARAM_INVALID_TYPE_ERROR", "atomic"),
        ({"name": 5}, "REGEX_PARAM_INVALID_TYPE_ERROR", "name"),
        ({"flags": "i", "capturing": False}, "REGEX_PARAM_INVALID_TYPE_ERROR", "flags"),
        ({"flags_off": {"i"}, "capturing": False}, "REGEX_PARAM_INVALID_TYPE_ERROR", "flags_off"),
        ({"flags_off": {Flag.ASCII}, "capturing": False}, "REGEX_GROUP_FLAGS_OFF_RESTRICTED_ERROR", "flags_off"),
        ({"flags": {Flag.MULTILINE}, "flags_off": {Flag.MULTILINE}, "capturing": False}, "REGEX_GROUP_FLAGS_OVERLAP_ERROR", "flags and flags_off"),
        ({"flags": {Flag.ASCII, Flag.UNICODE}, "capturing": False}, "REGEX_GROUP_ASCII_UNICODE_CONFLICT_ERROR", "flags"),
    ],
)
def test_group_rejects_invalid_arguments(kwargs: Any, error_name: str, label: str) -> None:
    with pytest.raises(ParamError) as error:
        Group(DIGIT, **kwargs)
    assert error.value.error_name == error_name
    assert error.value.label == label
