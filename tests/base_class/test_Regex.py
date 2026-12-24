import pytest
from simplibs.exception import ParamError
from simplibs.regex import DIGIT
from simplibs.regex.base_class.Regex import Regex
from simplibs.regex.base_class.enums.Precedence import Precedence


class DummyRegex(Regex):
    """Concrete subclass of Regex for testing base class functionality."""
    def __init__(self, pattern: str, precedence: Precedence = Precedence.ATOM, fixed_len: int | None = None, wrap_repeat: bool = False, usable_char_class: bool = False):
        self._pattern = pattern
        # These two shadow class attributes, so they bypass the "set once" guard.
        object.__setattr__(self, "_precedence", precedence)
        self._fixed_len = fixed_len
        self._wrap_repeat = wrap_repeat
        object.__setattr__(self, "_usable_in_char_class", usable_char_class)

    def to_pattern(self) -> str:
        return self._pattern

    def fixed_length(self) -> int | None:
        return self._fixed_len

    def needs_wrap_for_repeat(self) -> bool:
        return self._wrap_repeat


def test_regex_is_abstract() -> None:
    with pytest.raises(TypeError):
        Regex()  # type: ignore


def test_default_attributes() -> None:
    node = DummyRegex("test")
    assert node._precedence == Precedence.ATOM
    assert node._usable_in_char_class is False
    assert node.fixed_length() is None
    assert node.needs_wrap_for_repeat() is False


def test_render_no_wrap() -> None:
    node = DummyRegex("abc", precedence=Precedence.ATOM)
    # Parent has SEQUENCE precedence (1), child has ATOM (3) -> 3 < 1 is False -> no wrap
    assert node.render(Precedence.SEQUENCE) == "abc"


def test_render_with_wrap() -> None:
    node = DummyRegex("a|b", precedence=Precedence.ALTERNATION)
    # Parent has SEQUENCE precedence (1), child has ALTERNATION (0) -> 0 < 1 is True -> wrap
    assert node.render(Precedence.SEQUENCE) == "(?:a|b)"


def test_to_char_class_fragment_default() -> None:
    node = DummyRegex("abc")
    assert node.to_char_class_fragment() == "abc"


def test_compile() -> None:
    node = DummyRegex(r"\d+")
    compiled = node.compile()
    assert compiled.pattern == r"\d+"
    assert compiled.match("123") is not None


def test_operators_addition() -> None:
    node1 = DummyRegex("a")
    node2 = DummyRegex("b")

    seq1 = node1 + node2
    from simplibs.regex.containers.Sequence import Sequence
    assert isinstance(seq1, Sequence)

    # Test __radd__ directly with another Regex object
    seq2 = node1.__radd__(node2)
    assert isinstance(seq2, Sequence)
    assert seq2.to_pattern() == "ba"


def test_operators_alternation() -> None:
    node1 = DummyRegex("a")
    node2 = DummyRegex("b")

    alt1 = node1 | node2
    from simplibs.regex.containers.Alternation import Alternation
    assert isinstance(alt1, Alternation)

    alt2 = DummyRegex("a") | node2
    assert isinstance(alt2, Alternation)


def test_a_node_attribute_cannot_be_changed_or_deleted() -> None:
    node = DummyRegex("test")
    with pytest.raises(ParamError) as error:
        node._pattern = "other"
    assert error.value.error_name == "REGEX_NODE_IMMUTABLE_ERROR"
    assert error.value.label == "_pattern"
    with pytest.raises(ParamError) as error:
        del node._pattern
    assert error.value.error_name == "REGEX_NODE_IMMUTABLE_ERROR"
    assert error.value.label == "_pattern"
    assert node.to_pattern() == "test"


def test_a_built_in_node_has_no_instance_dict() -> None:
    assert not hasattr(DIGIT, "__dict__")
    with pytest.raises(ParamError) as error:
        DIGIT.kind = None
    assert error.value.error_name == "REGEX_NODE_IMMUTABLE_ERROR"
    assert error.value.label == "kind"


def test_base_implementations_of_optional_contract() -> None:
    node = DummyRegex("a")
    with pytest.raises(NotImplementedError):
        Regex.to_pattern(node)
    assert Regex.fixed_length(node) is None


@pytest.mark.parametrize("operation", ["__add__", "__radd__", "__or__", "__ror__"])
def test_operators_decline_a_non_regex(operation: str) -> None:
    assert getattr(DIGIT, operation)("a") is NotImplemented


@pytest.mark.parametrize(("operation", "expected"), [("__radd__", "a\\d"), ("__ror__", "a|\\d")])
def test_reflected_operators_keep_the_order(operation: str, expected: str) -> None:
    assert getattr(DIGIT, operation)(DummyRegex("a")).to_pattern() == expected
