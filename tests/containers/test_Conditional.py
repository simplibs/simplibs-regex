import pytest
from simplibs.exception import ParamError
from simplibs.regex.base_class.Regex import Regex
from simplibs.regex.containers.Conditional import Conditional


class DummyNode(Regex):
    def __init__(self, pattern: str, fixed_len: int | None = None):
        self._pattern = pattern
        self._fixed_len = fixed_len

    def to_pattern(self) -> str:
        return self._pattern

    def fixed_length(self) -> int | None:
        return self._fixed_len


def test_conditional_validation_id() -> None:
    yes = DummyNode("a")
    # Invalid numeric ID (< 1)
    with pytest.raises(ParamError) as error:
        Conditional(0, yes)
    assert error.value.error_name == "REGEX_CONDITIONAL_INVALID_NUMERIC_ID_ERROR"
    # Invalid string identifier
    with pytest.raises(ParamError) as error:
        Conditional("invalid-name!", yes)
    assert error.value.error_name == "REGEX_PARAM_NOT_IDENTIFIER_ERROR"
    assert error.value.label == "id_or_name"
    # Invalid type (caught by @validate_call as ValidationError)
    with pytest.raises(ParamError) as error:
        Conditional(3.14, yes)  # type: ignore
    assert error.value.error_name == "REGEX_CONDITIONAL_INVALID_ID_TYPE_ERROR"


def test_conditional_validation_branches() -> None:
    with pytest.raises(ParamError) as error:
        Conditional(1, "not-regex")  # type: ignore
    assert error.value.error_name == "REGEX_PARAM_INVALID_TYPE_ERROR"
    assert error.value.label == "yes"
    with pytest.raises(ParamError) as error:
        Conditional(1, DummyNode("a"), no="not-regex")  # type: ignore
    assert error.value.error_name == "REGEX_PARAM_INVALID_TYPE_ERROR"
    assert error.value.label == "no"
    assert error.value.error_name == "REGEX_PARAM_INVALID_TYPE_ERROR"
    assert error.value.label == "no"


def test_conditional_patterns() -> None:
    yes = DummyNode("a")
    no = DummyNode("b")

    cond_without_no = Conditional(1, yes)
    assert cond_without_no.to_pattern() == "(?(1)a)"

    cond_with_no = Conditional("group_name", yes, no)
    assert cond_with_no.to_pattern() == "(?(group_name)a|b)"


def test_conditional_fixed_length() -> None:
    yes_fixed = DummyNode("a", fixed_len=2)
    yes_diff = DummyNode("abc", fixed_len=3)
    no_fixed = DummyNode("b", fixed_len=2)

    # Without 'no' branch, length is always None (optional)
    assert Conditional(1, yes_fixed).fixed_length() is None

    # With both branches having identical fixed length
    assert Conditional(1, yes_fixed, no_fixed).fixed_length() == 2

    # With both branches having different fixed lengths
    assert Conditional(1, yes_fixed, yes_diff).fixed_length() is None