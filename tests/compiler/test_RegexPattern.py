from typing import Any

import pytest
from simplibs.exception import ValidationError
from simplibs.regex.compiler.RegexPattern import RegexPattern
from simplibs.regex.containers.Group import Group
from simplibs.regex.elements.Literal import Literal
from simplibs.regex.flags.Flag import Flag
from simplibs.regex.presets.any_character import ANY
from simplibs.regex.presets.anchors import START
from simplibs.regex.presets.character_types import DIGIT
from simplibs.regex.presets.groups import NAMED_GROUP
from simplibs.regex.presets.quantifiers import ONE_OR_MORE
from simplibs.exception import ParamError
from simplibs.regex import EXACTLY


def _duplicate_group_names():
    """A tree no single node can reject: only `re.compile` sees both names."""
    return Group(DIGIT, name="a") + Group(DIGIT, name="a")


def test_regex_pattern_execution() -> None:
    pattern = RegexPattern(Literal("test"))

    assert pattern.pattern_string == "test"

    assert pattern.search("this is a test string") is not None
    assert pattern.search("no match here") is None

    assert pattern.match("test string") is not None
    assert pattern.match("string test") is None

    assert pattern.fullmatch("test") is not None
    assert pattern.fullmatch("test string") is None

    assert RegexPattern(Literal("a")).findall("banana") == ["a", "a", "a"]
    assert pattern.sub("passed", "this is a test") == "this is a passed"
    assert RegexPattern(Literal("-")).split("a-b-c") == ["a", "b", "c"]


def test_pos_and_endpos_are_passed_through() -> None:
    a = RegexPattern(Literal("a"))
    assert a.search("baa", 1).span() == (1, 2)
    assert a.search("baa", 0, 1) is None
    assert a.match("baa", 1) is not None
    assert RegexPattern(Literal("ab")).fullmatch("abc", 0, 2) is not None


def test_sub_subn_and_split_respect_counts() -> None:
    a = RegexPattern(Literal("a"))
    assert a.subn("x", "banana") == ("bxnxnx", 3)
    assert a.subn("x", "banana", 1) == ("bxnana", 1)
    assert a.sub("x", "banana", 2) == "bxnxna"
    assert RegexPattern(Literal("-")).split("a-b-c", 1) == ["a", "b-c"]


def test_findall_returns_group_contents_and_finditer_yields_matches() -> None:
    numbers = RegexPattern(NAMED_GROUP(ONE_OR_MORE(DIGIT), "n"))
    assert numbers.findall("a1 b22") == ["1", "22"]
    assert [m.group("n") for m in numbers.finditer("a1 b22")] == ["1", "22"]


# ----------------------------------------------------------------------
# Flags
# ----------------------------------------------------------------------
def test_regex_pattern_with_flags() -> None:
    pattern = RegexPattern(Literal("TEST"), flags=frozenset({Flag.IGNORECASE}))
    assert pattern.search("hello test world") is not None
    assert RegexPattern(Literal("TEST")).search("hello test world") is None


def test_top_level_flags_are_not_rendered_into_the_pattern_string() -> None:
    pattern = RegexPattern(Literal("a"), flags=frozenset({Flag.IGNORECASE}))
    assert pattern.pattern_string == "a"


def test_multiline_and_dotall_flags_change_matching() -> None:
    anchored = START + Literal("b")
    assert RegexPattern(anchored).search("a\nb") is None
    assert RegexPattern(anchored, flags=frozenset({Flag.MULTILINE})).search("a\nb") is not None

    dotted = Literal("a") + ANY + Literal("b")
    assert RegexPattern(dotted).search("a\nb") is None
    assert RegexPattern(dotted, flags=frozenset({Flag.DOTALL})).search("a\nb") is not None


@pytest.mark.parametrize("flags", [{Flag.IGNORECASE}, frozenset({Flag.IGNORECASE})])
def test_flags_accept_set_and_frozenset(flags: Any) -> None:
    assert RegexPattern(Literal("a"), flags=flags).search("A") is not None


def test_ascii_together_with_unicode_is_rejected() -> None:
    with pytest.raises(ValidationError) as error:
        RegexPattern(Literal("a"), flags=frozenset({Flag.ASCII, Flag.UNICODE}))
    assert error.value.error_name == "REGEX_COMPILER_INVALID_PATTERN_ERROR"


# ----------------------------------------------------------------------
# Eager vs lazy compilation
# ----------------------------------------------------------------------
def test_eager_compiles_at_construction() -> None:
    assert RegexPattern(Literal("a"))._compiled is not None


def test_lazy_compiles_on_first_use_and_caches() -> None:
    pattern = RegexPattern(Literal("a"), lazy=True)
    assert pattern._compiled is None

    assert pattern.search("a") is not None
    assert pattern._compiled is not None
    assert pattern.compiled is pattern.compiled


def test_invalid_tree_fails_at_construction_when_eager() -> None:
    with pytest.raises(ValidationError) as error:
        RegexPattern(_duplicate_group_names())
    assert error.value.error_name == "REGEX_COMPILER_INVALID_PATTERN_ERROR"


def test_invalid_tree_fails_on_first_use_when_lazy() -> None:
    pattern = RegexPattern(_duplicate_group_names(), lazy=True)   # no error yet
    with pytest.raises(ValidationError) as error:
        pattern.search("12")
    assert error.value.error_name == "REGEX_COMPILER_INVALID_PATTERN_ERROR"
    with pytest.raises(ValidationError) as error:                          # not cached as "compiled"
        pattern.search("12")
    assert error.value.error_name == "REGEX_COMPILER_INVALID_PATTERN_ERROR"


# ----------------------------------------------------------------------
# Input validation and repr
# ----------------------------------------------------------------------
def test_node_must_be_a_regex() -> None:
    with pytest.raises(ParamError) as error:
        RegexPattern("abc")
    assert error.value.error_name == "REGEX_PARAM_INVALID_TYPE_ERROR"
    assert error.value.label == "node"


def test_repr_shows_description_only_when_given() -> None:
    assert "description" not in repr(RegexPattern(Literal("a")))
    assert "description='year'" in repr(RegexPattern(Literal("a"), description="year"))


@pytest.mark.parametrize(
    ("kwargs", "label"),
    [
        ({"flags": "i"}, "flags"),
        ({"flags": {"i"}}, "flags"),
        ({"description": 5}, "description"),
        ({"lazy": "no"}, "lazy"),
    ],
)
def test_arguments_of_a_wrong_type_are_rejected(kwargs: dict, label: str) -> None:
    with pytest.raises(ParamError) as error:
        RegexPattern(DIGIT, **kwargs)
    assert error.value.error_name == "REGEX_PARAM_INVALID_TYPE_ERROR"
    assert error.value.label == label


@pytest.mark.parametrize(
    ("method", "expected"), [("match", "2"), ("findall", ["2", "3"]), ("finditer", ["2", "3"])]
)
def test_pos_and_endpos_limit_the_searched_part(method: str, expected: Any) -> None:
    pattern = RegexPattern(DIGIT)
    result = getattr(pattern, method)("1234", 1, 3)
    if method == "match":
        result = result.group()
    elif method == "finditer":
        result = [m.group() for m in result]
    assert result == expected


@pytest.mark.parametrize("method", ["findall", "finditer"])
def test_pos_alone_skips_the_start(method: str) -> None:
    assert len(list(getattr(RegexPattern(DIGIT), method)("123", 1))) == 2


def test_sub_accepts_a_function() -> None:
    assert RegexPattern(DIGIT).sub(lambda m: str(int(m.group()) + 1), "a1") == "a2"


def test_too_large_repetition_count_is_a_card() -> None:
    with pytest.raises(ValidationError) as info:
        RegexPattern(EXACTLY(DIGIT, 2**32))
    assert info.value.error_name == "REGEX_COMPILER_INVALID_PATTERN_ERROR"
    assert isinstance(info.value, OverflowError)
