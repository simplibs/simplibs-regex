import sys
from typing import Any

import pytest
from simplibs.exception import ParamError
from simplibs.regex.compiler.RegexPattern import RegexPattern
from simplibs.regex.elements.Anchor import Anchor, AnchorKind
from simplibs.regex.elements.CharacterClass import CharacterClass
from simplibs.regex.elements.Literal import Literal
from simplibs.regex.flags.Flag import Flag
from simplibs.regex.testing import assert_pattern

_PORTABLE_KINDS = [kind for kind in AnchorKind if kind.name != "END_STRING_PY314"]


# Anchors are zero-width: `fullmatch` cannot say anything useful about them
# with non-empty text, so the pattern string is checked with assert_pattern
# and the behaviour is checked through RegexPattern.search below.
@pytest.mark.parametrize(
    ("kind", "expected"),
    [
        (AnchorKind.START, "^"),
        (AnchorKind.END, "$"),
        (AnchorKind.START_STRING, "\\A"),
        (AnchorKind.END_STRING, "\\Z"),
        (AnchorKind.WORD_BOUNDARY, "\\b"),
        (AnchorKind.NON_WORD_BOUNDARY, "\\B"),
    ],
)
def test_anchor_pattern(subtests: Any, kind: AnchorKind, expected: str) -> None:
    assert_pattern(subtests, Anchor(kind), expected, verbose=False)


@pytest.mark.parametrize("kind", _PORTABLE_KINDS)
def test_anchor_fixed_length_is_zero(kind: AnchorKind) -> None:
    assert Anchor(kind).fixed_length() == 0


def test_anchor_stores_kind() -> None:
    assert Anchor(AnchorKind.START).kind is AnchorKind.START


def test_anchor_invalid_kind() -> None:
    with pytest.raises(ParamError) as error:
        Anchor("^")  # type: ignore[arg-type]
    assert error.value.error_name == "REGEX_PARAM_INVALID_TYPE_ERROR"
    assert error.value.label == "kind"


def test_anchor_not_usable_in_char_class() -> None:
    assert Anchor._usable_in_char_class is False
    with pytest.raises(ParamError) as error:
        CharacterClass(Anchor(AnchorKind.START))
    assert error.value.error_name == "REGEX_CHARACTER_CLASS_ITEM_NOT_ALLOWED_ERROR"


def test_start_is_line_start_only_with_multiline() -> None:
    start = Anchor(AnchorKind.START) + Literal("b")
    start_string = Anchor(AnchorKind.START_STRING) + Literal("b")
    multiline = frozenset({Flag.MULTILINE})

    assert RegexPattern(start).search("a\nb") is None
    assert RegexPattern(start, flags=multiline).search("a\nb") is not None
    assert RegexPattern(start_string, flags=multiline).search("a\nb") is None


def test_end_differs_from_end_string_before_trailing_newline() -> None:
    dollar = RegexPattern(Literal("a") + Anchor(AnchorKind.END))
    end_string = RegexPattern(Literal("a") + Anchor(AnchorKind.END_STRING))

    assert dollar.search("a\n") is not None
    assert end_string.search("a\n") is None
    assert end_string.search("a") is not None


def test_word_boundaries() -> None:
    boundary = Anchor(AnchorKind.WORD_BOUNDARY)
    non_boundary = Anchor(AnchorKind.NON_WORD_BOUNDARY)

    whole_word = RegexPattern(boundary + Literal("cat") + boundary)
    assert whole_word.search("a cat!") is not None
    assert whole_word.search("concat") is None

    inside_word = RegexPattern(non_boundary + Literal("cat"))
    assert inside_word.search("concat") is not None
    assert inside_word.search(" cat") is None


@pytest.mark.skipif(sys.version_info < (3, 14), reason="`\\z` needs Python 3.14+")
def test_anchor_end_string_py314(subtests: Any) -> None:
    assert_pattern(subtests, Anchor(AnchorKind.END_STRING_PY314), "\\z", verbose=False)


@pytest.mark.skipif(sys.version_info >= (3, 14), reason="`\\z` is valid on 3.14+")
def test_anchor_end_string_py314_rejected_on_older_python() -> None:
    with pytest.raises(ParamError) as error:
        Anchor(AnchorKind.END_STRING_PY314)
    assert error.value.error_name == "REGEX_ANCHOR_REQUIRES_PYTHON_314_ERROR"


# Simulates an interpreter older than the guard requires, so the rejection
# branch of `Anchor` is executed (and covered) on every Python version,
# 3.14+ included.
def test_anchor_end_string_py314_guard(monkeypatch: pytest.MonkeyPatch) -> None:
    # `sys.modules`, because the class `Anchor` shadows its module's name.
    monkeypatch.setattr(sys.modules[Anchor.__module__], "_PY314", (sys.maxsize,))

    with pytest.raises(ParamError) as error:
        Anchor(AnchorKind.END_STRING_PY314)
    assert error.value.error_name == "REGEX_ANCHOR_REQUIRES_PYTHON_314_ERROR"
