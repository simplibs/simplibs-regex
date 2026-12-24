from typing import Any

import re

import pytest
from simplibs.exception import ParamError
from simplibs.regex.elements.CharacterCode import CharacterCode, CharacterCodeKind


def test_char_code() -> None:
    assert CharacterCode(CharacterCodeKind.HEX, 0x41).to_pattern() == "\\x41"
    assert CharacterCode(CharacterCodeKind.UNICODE_SHORT, 0xFFFF).to_pattern() == "\\uffff"
    assert CharacterCode(CharacterCodeKind.UNICODE_LONG, 0x10FFFF).to_pattern() == "\\U0010ffff"
    assert CharacterCode(CharacterCodeKind.NAMED, "BULLET").to_pattern() == "\\N{BULLET}"
    assert CharacterCode(CharacterCodeKind.OCTAL, 0o77).to_pattern() == "\\077"
    assert CharacterCode(CharacterCodeKind.HEX, 0x41).fixed_length() == 1


def test_char_code_octal_upper_bound() -> None:
    node = CharacterCode(CharacterCodeKind.OCTAL, 0o377)
    assert node.to_pattern() == "\\377"
    re.compile(node.to_pattern())  # really is valid for `re`

    with pytest.raises(ParamError) as error:
        CharacterCode(CharacterCodeKind.OCTAL, 0o400)
    assert error.value.error_name == "REGEX_CHARACTER_CODE_OUT_OF_RANGE_ERROR"

    with pytest.raises(re.error):  # confirms the boundary comes from `re` itself
        re.compile("\\400")


def test_char_code_hex_out_of_range() -> None:
    with pytest.raises(ParamError) as error:
        CharacterCode(CharacterCodeKind.HEX, 0x100)
    assert error.value.error_name == "REGEX_CHARACTER_CODE_OUT_OF_RANGE_ERROR"


@pytest.mark.parametrize("name", ["BULLET", "bullet", "LINE FEED"])
def test_named_accepts_known_names(name: str) -> None:
   assert CharacterCode(CharacterCodeKind.NAMED, name).to_pattern() == f"\\N{{{name}}}"


@pytest.mark.parametrize("name", ["NOPE", "KATAKANA LETTER AINU P"])
def test_named_rejects_unknown_names(name: str) -> None:
   with pytest.raises(ParamError) as error:
       CharacterCode(CharacterCodeKind.NAMED, name)
   assert error.value.error_name == "REGEX_CHARACTER_CODE_UNKNOWN_NAME_ERROR"


@pytest.mark.parametrize(
    ("kind", "value", "error_name", "label"),
    [
        ("hex", 65, "REGEX_CHARACTER_CODE_INVALID_KIND_ERROR", "kind"),
        (CharacterCodeKind.NAMED, 5, "REGEX_CHARACTER_CODE_INVALID_NAMED_VALUE_ERROR", "value"),
        (CharacterCodeKind.HEX, "41", "REGEX_CHARACTER_CODE_INVALID_TYPE_ERROR", "value"),
    ],
)
def test_wrong_kind_or_value_type_is_rejected(kind: Any, value: Any, error_name: str, label: str) -> None:
    with pytest.raises(ParamError) as error:
        CharacterCode(kind, value)
    assert error.value.error_name == error_name
    assert error.value.label == label
