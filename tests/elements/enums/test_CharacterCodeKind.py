import pytest

from simplibs.regex.elements.enums.CharacterCodeKind import CharacterCodeKind


@pytest.mark.parametrize(
    ("name", "value"),
    [
        ("HEX", 'hex'),
        ("UNICODE_SHORT", 'u_short'),
        ("UNICODE_LONG", 'u_long'),
        ("NAMED", 'named'),
        ("OCTAL", 'octal'),
    ],
)
def test_member_value(name: str, value: str) -> None:
    assert CharacterCodeKind[name].value == value


def test_members_are_exactly_these() -> None:
    assert len(CharacterCodeKind) == 5
