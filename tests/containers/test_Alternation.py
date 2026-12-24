import pytest
from simplibs.exception import ParamError
from simplibs.regex.base_class.Regex import Regex, Precedence
from simplibs.regex.containers.Alternation import Alternation


class DummyNode(Regex):
    def __init__(self, pattern: str, precedence: Precedence = Precedence.ATOM, fixed_len: int | None = None):
        self._pattern = pattern
        object.__setattr__(self, "_precedence", precedence)  # shadows a class attribute
        self._fixed_len = fixed_len

    def to_pattern(self) -> str:
        return self._pattern

    def fixed_length(self) -> int | None:
        return self._fixed_len


def test_alternation_requires_nodes() -> None:
    with pytest.raises(ParamError) as error:
        Alternation()
    assert error.value.error_name == "REGEX_CONTAINER_NO_NODES_ERROR"


def test_alternation_invalid_node_type() -> None:
    with pytest.raises(ParamError) as error:
        Alternation(DummyNode("a"), "not-a-regex")  # type: ignore
    assert error.value.error_name == "REGEX_NODE_NOT_REGEX_ERROR"


def test_alternation_flattening() -> None:
    alt1 = Alternation(DummyNode("a"), DummyNode("b"))
    alt2 = Alternation(alt1, DummyNode("c"))
    assert tuple(n.to_pattern() for n in alt2.nodes) == ("a", "b", "c")
    assert alt2.to_pattern() == "a|b|c"


def test_alternation_fixed_length() -> None:
    # All branches have the same fixed length
    alt_fixed = Alternation(DummyNode("cat", fixed_len=3), DummyNode("dog", fixed_len=3))
    assert alt_fixed.fixed_length() == 3

    # Branches have different lengths
    alt_diff = Alternation(DummyNode("a", fixed_len=1), DummyNode("abc", fixed_len=3))
    assert alt_diff.fixed_length() is None

    # Branches have unknown lengths (None)
    alt_none = Alternation(DummyNode("a", fixed_len=None), DummyNode("b", fixed_len=None))
    assert alt_none.fixed_length() is None