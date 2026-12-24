import pytest

from simplibs.regex.elements.enums.CharacterTypeKind import CharacterTypeKind


@pytest.mark.parametrize(
    ("name", "value"),
    [
        ("DIGIT", '\\d'),
        ("NON_DIGIT", '\\D'),
        ("WORD_CHARACTER", '\\w'),
        ("NON_WORD_CHARACTER", '\\W'),
        ("WHITESPACE", '\\s'),
        ("NON_WHITESPACE", '\\S'),
    ],
)
def test_member_value(name: str, value: str) -> None:
    assert CharacterTypeKind[name].value == value


def test_members_are_exactly_these() -> None:
    assert len(CharacterTypeKind) == 6
