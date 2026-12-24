import pytest
from simplibs.exception import ParamError
from simplibs.regex.base_class.Regex import Regex
from simplibs.regex.containers.Sequence import Sequence


class DummyNode(Regex):
    def __init__(self, pattern: str, fixed_len: int | None = None):
        self._pattern = pattern
        self._fixed_len = fixed_len

    def to_pattern(self) -> str:
        return self._pattern

    def fixed_length(self) -> int | None:
        return self._fixed_len


def test_sequence_requires_nodes() -> None:
    with pytest.raises(ParamError) as error:
        Sequence()
    assert error.value.error_name == "REGEX_CONTAINER_NO_NODES_ERROR"


def test_sequence_invalid_node_type() -> None:
    with pytest.raises(ParamError) as error:
        Sequence(DummyNode("a"), "not-a-regex")  # type: ignore
    assert error.value.error_name == "REGEX_NODE_NOT_REGEX_ERROR"


def test_sequence_flattening() -> None:
    seq1 = Sequence(DummyNode("a"), DummyNode("b"))
    seq2 = Sequence(seq1, DummyNode("c"))
    assert tuple(n.to_pattern() for n in seq2.nodes) == ("a", "b", "c")
    assert seq2.to_pattern() == "abc"


def test_sequence_fixed_length() -> None:
    seq_fixed = Sequence(DummyNode("a", fixed_len=2), DummyNode("b", fixed_len=3))
    assert seq_fixed.fixed_length() == 5

    seq_mixed = Sequence(DummyNode("a", fixed_len=2), DummyNode("b", fixed_len=None))
    assert seq_mixed.fixed_length() is None