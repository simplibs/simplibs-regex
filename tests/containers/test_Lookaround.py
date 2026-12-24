import pytest
from simplibs.exception import ParamError
from simplibs.regex.base_class.Regex import Regex
from simplibs.regex.containers.Lookaround import Lookaround, LookaroundDirection
from simplibs.regex import DIGIT


class DummyNode(Regex):
    def __init__(self, pattern: str, fixed_len: int | None = None):
        self._pattern = pattern
        self._fixed_len = fixed_len

    def to_pattern(self) -> str:
        return self._pattern

    def fixed_length(self) -> int | None:
        return self._fixed_len


def test_lookaround_validation() -> None:
    inner_var = DummyNode("a", fixed_len=None)
    inner_fixed = DummyNode("a", fixed_len=1)

    # Invalid inner type
    with pytest.raises(ParamError) as error:
        Lookaround("not-regex", direction=LookaroundDirection.AHEAD)  # type: ignore
    assert error.value.error_name == "REGEX_PARAM_INVALID_TYPE_ERROR"
    assert error.value.label == "inner"

    # Invalid direction type
    with pytest.raises(ParamError) as error:
        Lookaround(inner_fixed, direction="ahead")  # type: ignore
    assert error.value.error_name == "REGEX_PARAM_INVALID_TYPE_ERROR"
    assert error.value.label == "direction"

    # Point 3 enforcement: variable-length lookbehind must raise ValueError
    with pytest.raises(ParamError) as error:
        Lookaround(inner_var, direction=LookaroundDirection.BEHIND)
    assert error.value.error_name == "REGEX_LOOKAROUND_VARIABLE_LENGTH_LOOKBEHIND_ERROR"

    # Fixed-length lookbehind should pass
    look_behind = Lookaround(inner_fixed, direction=LookaroundDirection.BEHIND)
    assert look_behind.fixed_length() == 0


def test_lookaround_patterns() -> None:
    inner = DummyNode("abc", fixed_len=3)

    assert Lookaround(inner, direction=LookaroundDirection.AHEAD, negate=False).to_pattern() == "(?=abc)"
    assert Lookaround(inner, direction=LookaroundDirection.AHEAD, negate=True).to_pattern() == "(?!abc)"
    assert Lookaround(inner, direction=LookaroundDirection.BEHIND, negate=False).to_pattern() == "(?<=abc)"
    assert Lookaround(inner, direction=LookaroundDirection.BEHIND, negate=True).to_pattern() == "(?<!abc)"

def test_lookaround_fixed_length() -> None:
    inner = DummyNode("abc", fixed_len=3)
    look = Lookaround(inner, direction=LookaroundDirection.AHEAD)
    assert look.fixed_length() == 0


def test_negate_must_be_a_bool() -> None:
    with pytest.raises(ParamError) as error:
        Lookaround(DIGIT, direction=LookaroundDirection.AHEAD, negate="no")
    assert error.value.error_name == "REGEX_PARAM_INVALID_TYPE_ERROR"
    assert error.value.label == "negate"
