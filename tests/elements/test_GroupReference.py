import pytest
from simplibs.exception import ParamError
from simplibs.regex.compiler.RegexPattern import RegexPattern
from simplibs.regex.containers.Group import Group
from simplibs.regex.containers.Sequence import Sequence
from simplibs.regex.elements.CharacterClass import CharacterClass
from simplibs.regex.elements.GroupReference import GroupReference
from simplibs.regex.elements.Literal import Literal
from simplibs.regex.presets.groups import NAMED_GROUP


def test_group_reference() -> None:
    assert GroupReference(1).to_pattern() == "\\1"
    assert GroupReference("year").to_pattern() == "(?P=year)"
    assert GroupReference(1).fixed_length() is None


@pytest.mark.parametrize("number", [1, 99])
def test_group_reference_valid_numbers(number: int) -> None:
    assert GroupReference(number).to_pattern() == f"\\{number}"


@pytest.mark.parametrize("number", [0, -1, 100])
def test_group_reference_number_out_of_range(number: int) -> None:
    with pytest.raises(ParamError) as error:
        GroupReference(number)
    assert error.value.error_name == "REGEX_GROUP_REFERENCE_NUMERIC_OUT_OF_RANGE_ERROR"


@pytest.mark.parametrize("bad", [True, False, 1.5, None, b"a"])
def test_group_reference_invalid_type(bad: object) -> None:
    with pytest.raises(ParamError) as error:
        GroupReference(bad)  # type: ignore[arg-type]
    assert error.value.error_name == "REGEX_GROUP_REFERENCE_INVALID_TYPE_ERROR"


@pytest.mark.parametrize("bad", ["", "1abc", "a-b", "a b"])
def test_group_reference_invalid_name(bad: str) -> None:
    with pytest.raises(ParamError) as error:
        GroupReference(bad)
    assert error.value.error_name == "REGEX_GROUP_REFERENCE_INVALID_IDENTIFIER_ERROR"


def test_group_reference_not_usable_in_char_class() -> None:
    assert GroupReference._usable_in_char_class is False
    with pytest.raises(ParamError) as error:
        CharacterClass(GroupReference(1))
    assert error.value.error_name == "REGEX_CHARACTER_CLASS_ITEM_NOT_ALLOWED_ERROR"


def test_group_reference_wrapped_when_embedded() -> None:
    assert Sequence(GroupReference(1), Literal("0")).to_pattern() == "(?:\\1)0"
    assert Sequence(GroupReference("x"), Literal("0")).to_pattern() == "(?P=x)0"


def test_group_reference_numeric_end_to_end() -> None:
    pattern = RegexPattern(Group(Literal("a")) + GroupReference(1) + Literal("0"))
    assert pattern.fullmatch("aa0") is not None


def test_group_reference_named_end_to_end() -> None:
    pattern = RegexPattern(NAMED_GROUP(Literal("a"), "x") + GroupReference("x"))
    assert pattern.fullmatch("aa") is not None
    assert pattern.fullmatch("ab") is None