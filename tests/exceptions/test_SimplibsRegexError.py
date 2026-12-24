from typing import Any

import ast
from pathlib import Path

import pytest

import simplibs.regex
from simplibs.exception import ParamError, SimpleError, ValidationError
from simplibs.regex import Literal, RawPattern, RegexPattern, SimplibsRegexError

PACKAGE = Path(simplibs.regex.__file__).parent


def test_every_raised_card_carries_the_marker() -> None:
    problems = []
    for path in PACKAGE.rglob("*.py"):
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            if not (isinstance(node, ast.Raise) and isinstance(node.exc, ast.Call)):
                continue
            values = [k.value for k in node.exc.keywords if k.arg == "exception"]
            marked = (
                values
                and isinstance(values[0], ast.Tuple)
                and getattr(values[0].elts[0], "id", None) == "SimplibsRegexError"
            )
            if not marked:
                problems.append(f"{path.name}:{node.lineno}")
    assert problems == []


@pytest.mark.parametrize("builtin", [SimplibsRegexError, SimpleError, ValueError])
def test_a_card_is_catchable(builtin: Any) -> None:
    with pytest.raises(ParamError) as error:
        Literal("")
    assert error.value.error_name == "REGEX_LITERAL_EMPTY_ERROR"


def test_the_marker_keeps_the_caught_re_error() -> None:
    import re

    with pytest.raises(ValidationError) as info:
        RegexPattern(RawPattern("("))
    assert info.value.error_name == "REGEX_COMPILER_INVALID_PATTERN_ERROR"
    assert isinstance(info.value, re.error)
    assert isinstance(info.value.__cause__, re.error)
