from typing import Any

import pytest
from simplibs.exception import ParamError
from simplibs.regex.elements.CharacterClass import CharacterClass
from simplibs.regex.elements.CharacterType import CharacterType, CharacterTypeKind
from simplibs.regex.flags.Flag import Flag
from simplibs.regex.testing import assert_pattern

_CASES = [
    (CharacterTypeKind.DIGIT, "\\d", ["0", "5"], ["a", " ", "55", ""]),
    (CharacterTypeKind.NON_DIGIT, "\\D", ["a", " ", "-"], ["5", "ab"]),
    (CharacterTypeKind.WORD_CHARACTER, "\\w", ["a", "Z", "9", "_"], [" ", "-", "!"]),
    (CharacterTypeKind.NON_WORD_CHARACTER, "\\W", [" ", "-", "!"], ["a", "_", "9"]),
    (CharacterTypeKind.WHITESPACE, "\\s", [" ", "\t", "\n"], ["a", "5"]),
    (CharacterTypeKind.NON_WHITESPACE, "\\S", ["a", "5", "-"], [" ", "\n"]),
]


@pytest.mark.parametrize(
    ("kind", "expected", "matches", "non_matches"),
    _CASES,
    ids=[case[0].name for case in _CASES],
)
def test_character_type_pattern_and_matching(
    subtests: Any,
    kind: CharacterTypeKind,
    expected: str,
    matches: list[str],
    non_matches: list[str],
) -> None:
    assert_pattern(
        subtests, CharacterType(kind), expected,
        matches=matches, non_matches=non_matches,
        verbose=False,
    )


@pytest.mark.parametrize("kind", list(CharacterTypeKind))
def test_character_type_fixed_length(kind: CharacterTypeKind) -> None:
    assert CharacterType(kind).fixed_length() == 1


def test_character_type_stores_kind() -> None:
    assert CharacterType(CharacterTypeKind.WORD_CHARACTER).kind is CharacterTypeKind.WORD_CHARACTER


def test_character_type_invalid_kind() -> None:
    with pytest.raises(ParamError) as error:
        CharacterType("d")  # type: ignore[arg-type]
    assert error.value.error_name == "REGEX_PARAM_INVALID_TYPE_ERROR"
    assert error.value.label == "kind"


def test_character_type_usable_in_char_class(subtests: Any) -> None:
    assert CharacterType._usable_in_char_class is True
    node = CharacterClass(
        CharacterType(CharacterTypeKind.DIGIT),
        CharacterType(CharacterTypeKind.WHITESPACE),
    )
    assert_pattern(subtests, node, "[\\d\\s]", matches=["5", " "], non_matches=["a"], verbose=False)


def test_character_type_digit_is_unicode_unless_ascii(subtests: Any) -> None:
    digit = CharacterType(CharacterTypeKind.DIGIT)
    arabic_indic_three = "\u0663"

    assert_pattern(
        subtests, digit, "\\d",
        matches=["5", arabic_indic_three], intro="unicode",
        verbose=False,
    )
    assert_pattern(
        subtests, digit, "\\d",
        matches=["5"], non_matches=[arabic_indic_three],
        flags=frozenset({Flag.ASCII}), intro="ascii",
        verbose=False,
    )


def test_character_type_has_no_wildcard_member() -> None:
    assert "ANY" not in CharacterTypeKind.__members__