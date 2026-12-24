from typing import Any

import pytest
from simplibs.exception import ParamError
from simplibs.regex.elements.CharacterClass import CharacterClass
from simplibs.regex.elements.CharacterRange import CharacterRange
from simplibs.regex.testing import assert_pattern


@pytest.mark.parametrize(
    ("start", "end", "fragment"),
    [
        ("a", "z", "a-z"),
        ("0", "9", "0-9"),
        ("a", "a", "a-a"),
        ("]", "a", "\\]-a"),
        ("^", "a", "\\^-a"),
        ("\\", "^", "\\\\-\\^"),
    ],
)
def test_character_range_fragment(start: str, end: str, fragment: str) -> None:
    assert CharacterRange(start, end).to_char_class_fragment() == fragment


def test_character_range_fixed_length() -> None:
    assert CharacterRange("a", "z").fixed_length() == 1


def test_character_range_standalone_pattern_raises() -> None:
    with pytest.raises(ParamError) as error:
        CharacterRange("a", "z").to_pattern()
    assert error.value.error_name == "REGEX_CHARACTER_RANGE_NO_STANDALONE_PATTERN_ERROR"


def test_character_range_usable_in_char_class() -> None:
    assert CharacterRange._usable_in_char_class is True


@pytest.mark.parametrize(
    ("start", "end", "expected", "matches", "non_matches"),
    [
        ("a", "z", "[a-z]", ["a", "m", "z"], ["A", "0", "az", ""]),
        ("]", "a", "[\\]-a]", ["]", "^", "_", "`", "a"], ["A", "b"]),
        ("\\", "^", "[\\\\-\\^]", ["\\", "]", "^"], ["a"]),
    ],
)
def test_character_range_inside_class(
    subtests: Any,
    start: str,
    end: str,
    expected: str,
    matches: list[str],
    non_matches: list[str],
) -> None:
    assert_pattern(
        subtests, CharacterClass(CharacterRange(start, end)), expected,
        matches=matches, non_matches=non_matches,
        verbose=False,
    )


@pytest.mark.parametrize(
    ("start", "end", "label"),
    [
        ("ab", "z", "start"),
        ("a", "yz", "end"),
        ("", "z", "start"),
        ("a", "", "end"),
        (1, "z", "start"),
        ("a", None, "end"),
    ],
)
def test_character_range_invalid_boundary(start: Any, end: Any, label: str) -> None:
    with pytest.raises(ParamError) as error:
        CharacterRange(start, end)  # type: ignore[arg-type]
    assert error.value.error_name == "REGEX_CHARACTER_RANGE_INVALID_BOUNDARY_ERROR"
    assert error.value.label == label


def test_character_range_start_after_end() -> None:
    with pytest.raises(ParamError) as error:
        CharacterRange("z", "a")
    assert error.value.error_name == "REGEX_CHARACTER_RANGE_START_AFTER_END_ERROR"


def test_repr_works_without_a_standalone_pattern() -> None:
    assert repr(CharacterRange("a", "z")) == "CharacterRange('a', 'z')"
