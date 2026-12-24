import pytest
from simplibs.exception import ParamError
from simplibs.regex.base_class import Regex
from simplibs.regex.compiler.RegexPattern import RegexPattern
from simplibs.regex.containers.Repeat import Repeat
from simplibs.regex.elements.AnyCharacter import AnyCharacter
from simplibs.regex.elements.CharacterClass import CharacterClass
from simplibs.regex.elements.Literal import Literal
from simplibs.regex.flags.Flag import Flag


def test_any_character_is_regex() -> None:
    assert isinstance(AnyCharacter(), Regex)


def test_any_character_pattern() -> None:
    assert AnyCharacter().to_pattern() == "."


def test_any_character_fixed_length() -> None:
    assert AnyCharacter().fixed_length() == 1


def test_any_character_not_usable_in_char_class() -> None:
    assert AnyCharacter._usable_in_char_class is False
    with pytest.raises(ParamError) as error:
        CharacterClass(AnyCharacter())
    assert error.value.error_name == "REGEX_CHARACTER_CLASS_ITEM_NOT_ALLOWED_ERROR"


def test_any_character_composition() -> None:
    assert (Literal("a") + AnyCharacter() + Literal("c")).to_pattern() == "a.c"
    assert Repeat(AnyCharacter(), min=0, max=None).to_pattern() == ".*"


def test_any_character_matching() -> None:
    pattern = RegexPattern(AnyCharacter())

    assert pattern.fullmatch("a") is not None
    assert pattern.fullmatch("5") is not None
    assert pattern.fullmatch(" ") is not None
    assert pattern.fullmatch("\n") is None
    assert pattern.fullmatch("ab") is None
    assert pattern.fullmatch("") is None


def test_any_character_dotall() -> None:
    pattern = RegexPattern(AnyCharacter(), flags=frozenset({Flag.DOTALL}))

    assert pattern.fullmatch("\n") is not None