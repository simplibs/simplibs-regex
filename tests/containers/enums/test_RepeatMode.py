import pytest

from simplibs.regex.containers.enums.RepeatMode import RepeatMode


@pytest.mark.parametrize(
    ("name", "value"),
    [
        ("GREEDY", ''),
        ("LAZY", '?'),
        ("POSSESSIVE", '+'),
    ],
)
def test_member_value(name: str, value: str) -> None:
    assert RepeatMode[name].value == value


def test_members_are_exactly_these() -> None:
    assert len(RepeatMode) == 3
