from typing import Any

import re
import pytest
from simplibs.regex.flags.Flag import Flag


@pytest.mark.parametrize(
    ("member", "letter", "re_flag"),
    [
        (Flag.ASCII, "a", re.ASCII),
        (Flag.IGNORECASE, "i", re.IGNORECASE),
        (Flag.MULTILINE, "m", re.MULTILINE),
        (Flag.DOTALL, "s", re.DOTALL),
        (Flag.UNICODE, "u", re.UNICODE),
        (Flag.VERBOSE, "x", re.VERBOSE),
    ],
)
def test_flag_letter_and_re_flag(member: Any, letter: str, re_flag: Any) -> None:
    assert member.value == letter
    assert member.re_flag == re_flag


def test_flag_has_exactly_the_six_supported_members() -> None:
    assert {f.name for f in Flag} == {
        "ASCII", "IGNORECASE", "MULTILINE", "DOTALL", "UNICODE", "VERBOSE",
    }


def test_flag_letters_are_unique() -> None:
    letters = [f.value for f in Flag]
    assert len(letters) == len(set(letters))


def test_every_member_has_a_distinct_re_flag() -> None:
    re_flags = [f.re_flag for f in Flag]
    assert all(isinstance(rf, re.RegexFlag) for rf in re_flags)
    assert len(re_flags) == len(set(re_flags))


def test_re_flags_combine_with_or() -> None:
    combined = Flag.IGNORECASE.re_flag | Flag.MULTILINE.re_flag
    assert combined == re.IGNORECASE | re.MULTILINE


def test_member_lookup_by_letter() -> None:
    assert Flag("i") is Flag.IGNORECASE


@pytest.mark.parametrize("flag", list(Flag))
def test_inline_letter_is_accepted_by_re(flag: Any) -> None:
    re.compile(f"(?{flag.value}:x)")
