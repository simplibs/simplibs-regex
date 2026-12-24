import pytest
from simplibs.exception import ParamError
from simplibs.regex.elements.RawPattern import RawPattern
from simplibs.regex.compiler.RegexPattern import RegexPattern
from simplibs.regex.containers.Sequence import Sequence


def test_raw_pattern_basic() -> None:
    node = RawPattern(r"a{2,4}")
    assert node.to_pattern() == r"a{2,4}"


def test_raw_pattern_invalid_type() -> None:
    with pytest.raises(ParamError, match="REGEX_PARAM_INVALID_TYPE_ERROR") as error:
        RawPattern(123)  # type: ignore[arg-type]
    assert error.value.error_name == "REGEX_PARAM_INVALID_TYPE_ERROR"
    assert error.value.label == "text"


def test_raw_pattern_empty_string() -> None:
    with pytest.raises(ParamError, match="REGEX_RAW_PATTERN_EMPTY_ERROR") as error:
        RawPattern("")
    assert error.value.error_name == "REGEX_RAW_PATTERN_EMPTY_ERROR"


def test_raw_pattern_fixed_length() -> None:
    node = RawPattern(r"abc")
    assert node.fixed_length() is None


def test_raw_pattern_precedence_wrapping() -> None:
    node = Sequence(RawPattern(r"a|b"), RawPattern(r"c"))
    # Sequence precedence is SEQUENCE (1), RawPattern precedence is ALTERNATION (0).
    # ALTERNATION < SEQUENCE -> must wrap both in (?:...)
    assert node.to_pattern() == "(?:a|b)(?:c)"


def test_raw_pattern_compilation_and_search() -> None:
    pattern = RegexPattern(RawPattern(r"\b\d{3}\b"))

    match = pattern.search("Item 123 found")
    assert match is not None
    assert match.group(0) == "123"

    assert pattern.search("No digits here") is None