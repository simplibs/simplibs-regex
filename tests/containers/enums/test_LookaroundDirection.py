import pytest

from simplibs.regex.containers.enums.LookaroundDirection import LookaroundDirection


@pytest.mark.parametrize(
    ("name", "value"),
    [
        ("AHEAD", 'ahead'),
        ("BEHIND", 'behind'),
    ],
)
def test_member_value(name: str, value: str) -> None:
    assert LookaroundDirection[name].value == value


def test_members_are_exactly_these() -> None:
    assert len(LookaroundDirection) == 2
