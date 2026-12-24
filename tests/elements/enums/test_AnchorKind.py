import pytest

from simplibs.regex.elements.enums.AnchorKind import AnchorKind


@pytest.mark.parametrize(
    ("name", "value"),
    [
        ("START", '^'),
        ("END", '$'),
        ("START_STRING", '\\A'),
        ("END_STRING", '\\Z'),
        ("END_STRING_PY314", '\\z'),
        ("WORD_BOUNDARY", '\\b'),
        ("NON_WORD_BOUNDARY", '\\B'),
    ],
)
def test_member_value(name: str, value: str) -> None:
    assert AnchorKind[name].value == value


def test_members_are_exactly_these() -> None:
    assert len(AnchorKind) == 7
