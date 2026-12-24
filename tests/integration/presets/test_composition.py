from typing import Any

from simplibs.regex import (
    BACKSLASH,
    CASE_INSENSITIVE,
    DIGIT,
    END_STRING,
    EXACTLY,
    HEX_DIGIT,
    LOOKBEHIND,
    NEWLINE,
    NON_CAPTURING,
    ONE_OR_MORE,
    OPTIONAL,
    START_STRING,
    TAB,
    WHITESPACE,
    ZERO_OR_MORE,
    CharacterClass,
    Literal,
    RegexPattern,
)
from simplibs.regex.testing import assert_pattern


def test_string_anchors_around_a_literal(subtests: Any) -> None:
    node = START_STRING + Literal("ab") + END_STRING
    assert_pattern(subtests, node, "\\Aab\\Z", matches=["ab"], non_matches=["abc", "xab", "ab\n", ""], verbose=False)


def test_a_quantified_character_class(subtests: Any) -> None:
    assert_pattern(
        subtests, ONE_OR_MORE(HEX_DIGIT), "[0-9a-fA-F]+",
        matches=["ff00", "A1"], non_matches=["", "xyz"], verbose=False,
    )


def test_character_types_as_class_items(subtests: Any) -> None:
    assert_pattern(
        subtests, CharacterClass(DIGIT, WHITESPACE), "[\\d\\s]",
        matches=["5", " "], non_matches=["a"], verbose=False,
    )


def test_literal_presets_between_literals(subtests: Any) -> None:
    node = Literal("a") + TAB + Literal("b")
    assert_pattern(subtests, node, "a\\tb", matches=["a\tb"], non_matches=["ab", "a b"], verbose=False)


def test_literal_presets_as_class_items(subtests: Any) -> None:
    assert_pattern(
        subtests, CharacterClass(TAB, NEWLINE), "[\\t\\n]",
        matches=["\t", "\n"], non_matches=["a", " "], verbose=False,
    )
    assert_pattern(subtests, CharacterClass(BACKSLASH), "[\\\\]", matches=["\\"], non_matches=["/"], verbose=False)


def test_flags_apply_only_inside_their_group(subtests: Any) -> None:
    node = Literal("a") + CASE_INSENSITIVE(Literal("b"))
    assert_pattern(subtests, node, "a(?i:b)", matches=["ab", "aB"], non_matches=["AB", "a"], verbose=False)


def test_a_quantifier_wraps_a_multi_character_literal(subtests: Any) -> None:
    ab = Literal("ab")
    assert_pattern(subtests, EXACTLY(ab, 3), "(?:ab){3}", matches=["ababab"], non_matches=["ab", "abbb"], verbose=False)
    assert_pattern(subtests, OPTIONAL(ab), "(?:ab)?", matches=["", "ab"], non_matches=["a"], verbose=False)


def test_a_quantifier_does_not_wrap_a_single_token(subtests: Any) -> None:
    assert_pattern(subtests, EXACTLY(DIGIT, 3), "\\d{3}", matches=["123"], non_matches=["12"], verbose=False)
    assert_pattern(
        subtests, ZERO_OR_MORE(NON_CAPTURING(Literal("ab"))), "(?:ab)*",
        matches=["", "abab"], non_matches=["aba"], verbose=False,
    )


def test_a_quantifier_wraps_a_quantified_node(subtests: Any) -> None:
    assert_pattern(
        subtests, ZERO_OR_MORE(ONE_OR_MORE(Literal("a"))), "(?:a+)*",
        matches=["", "a", "aaa"], non_matches=["b"], verbose=False,
    )


def test_a_lookbehind_finds_digits_only_after_a_prefix() -> None:
    node = LOOKBEHIND(Literal("USD")) + ONE_OR_MORE(DIGIT)
    assert node.to_pattern() == "(?<=USD)\\d+"
    match = RegexPattern(node).search("USD42")
    assert match is not None and match.group() == "42"
    assert RegexPattern(node).search("EUR42") is None
