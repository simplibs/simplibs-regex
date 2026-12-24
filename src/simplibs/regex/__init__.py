# ======================================================================
# Exceptions
# ======================================================================
from .exceptions import SimplibsRegexError

# ======================================================================
# Base Class
# ======================================================================
from .base_class import Regex

# ======================================================================
# Compiler
# ======================================================================
from .compiler import RegexPattern

# ======================================================================
# Elements & Enums
# ======================================================================
from .elements import (
    Anchor,
    AnchorKind,
    AnyCharacter,
    CharacterClass,
    CharacterRange,
    CharacterType,
    CharacterTypeKind,
    CharacterCode,
    CharacterCodeKind,
    GroupReference,
    Literal,
    RawPattern,
)

# ======================================================================
# Containers & Enums
# ======================================================================
from .containers import (
    Alternation,
    Conditional,
    Group,
    Lookaround,
    LookaroundDirection,
    Repeat,
    RepeatMode,
    Sequence,
)

# ======================================================================
# Flags
# ======================================================================
from .flags import Flag

# ======================================================================
# Presets (Anchors)
# ======================================================================
from .presets.anchors import (
    END,
    END_STRING,
    NON_WORD_BOUNDARY,
    START,
    START_STRING,
    WORD_BOUNDARY,
)

# ======================================================================
# Presets (Any Character)
# ======================================================================
from .presets.any_character import ANY

# ======================================================================
# Presets (Character Types)
# ======================================================================
from .presets.character_types import (
    DIGIT,
    NON_DIGIT,
    NON_WHITESPACE,
    NON_WORD_CHARACTER,
    WHITESPACE,
    WORD_CHARACTER,
)

# ======================================================================
# Presets (Character Classes)
# ======================================================================
from .presets.character_classes import (
    ALPHANUMERIC,
    HEX_DIGIT,
    LETTER,
    LOWERCASE_LETTER,
    UPPERCASE_LETTER,
)

# ======================================================================
# Presets (Groups)
# ======================================================================
from .presets.groups import (
    ATOMIC_GROUP,
    CASE_INSENSITIVE,
    NAMED_GROUP,
    NON_CAPTURING,
    VERBOSE_GROUP,
    WITH_FLAGS,
)

# ======================================================================
# Presets (Lookaround)
# ======================================================================
from .presets.lookaround import (
    LOOKAHEAD,
    LOOKBEHIND,
    NEGATIVE_LOOKAHEAD,
    NEGATIVE_LOOKBEHIND,
)

# ======================================================================
# Presets (Literals)
# ======================================================================
from .presets.literals import (
    BACKSLASH,
    BELL,
    CARRIAGE_RETURN,
    FORM_FEED,
    NEWLINE,
    TAB,
    VERTICAL_TAB,
)

# ======================================================================
# Presets (Quantifiers)
# ======================================================================
from .presets.quantifiers import (
    AT_LEAST,
    BETWEEN,
    EXACTLY,
    ONE_OR_MORE,
    OPTIONAL,
    ZERO_OR_MORE,
)


__all__ = [
    # Exceptions
    "SimplibsRegexError",
    # Base Class
    "Regex",
    # Compiler
    "RegexPattern",
    # Elements & Enums
    "Anchor",
    "AnchorKind",
    "AnyCharacter",
    "CharacterClass",
    "CharacterRange",
    "CharacterType",
    "CharacterTypeKind",
    "CharacterCode",
    "CharacterCodeKind",
    "GroupReference",
    "Literal",
    "RawPattern",
    # Containers & Enums
    "Alternation",
    "Conditional",
    "Group",
    "Lookaround",
    "LookaroundDirection",
    "Repeat",
    "RepeatMode",
    "Sequence",
    # Flags
    "Flag",
    # Presets - Anchors
    "END",
    "END_STRING",
    "NON_WORD_BOUNDARY",
    "START",
    "START_STRING",
    "WORD_BOUNDARY",
    # Any character
    "ANY",
    # Presets - Character Types
    "DIGIT",
    "NON_DIGIT",
    "NON_WHITESPACE",
    "NON_WORD_CHARACTER",
    "WHITESPACE",
    "WORD_CHARACTER",
    # Presets - Character Classes
    "ALPHANUMERIC",
    "HEX_DIGIT",
    "LETTER",
    "LOWERCASE_LETTER",
    "UPPERCASE_LETTER",
    # Presets - Groups
    "ATOMIC_GROUP",
    "CASE_INSENSITIVE",
    "NAMED_GROUP",
    "NON_CAPTURING",
    "VERBOSE_GROUP",
    "WITH_FLAGS",
    # Presets - Lookaround
    "LOOKAHEAD",
    "LOOKBEHIND",
    "NEGATIVE_LOOKAHEAD",
    "NEGATIVE_LOOKBEHIND",
    # Presets - Literals
    "BACKSLASH",
    "BELL",
    "CARRIAGE_RETURN",
    "FORM_FEED",
    "NEWLINE",
    "TAB",
    "VERTICAL_TAB",
    # Presets - Quantifiers
    "AT_LEAST",
    "BETWEEN",
    "EXACTLY",
    "ONE_OR_MORE",
    "OPTIONAL",
    "ZERO_OR_MORE",
]


_DESIGN_NOTES = """
# simplibs-regex — Package Root

## Purpose
The `simplibs-regex` root package provides a clean, expressive,
and type-safe Domain Specific Language (DSL) for constructing,
composing, and compiling regular expressions in Python.
It decouples primitive AST nodes from structural containers
and ergonomic presets, ensuring robust IDE support
and fail-fast validation.

## Internal Components Registry

| Sub-Package / Module | Type             | Description                                                                         |
| :------------------- | :--------------- | :---------------------------------------------------------------------------------- |
| `exceptions`         | Errors           | Origin marker of every error card (`SimplibsRegexError`).                           |
| `_validations`       | Internal         | Guards shared by more than one sub-package.                                         |
| `base_class`         | Foundation       | Provides the root abstract AST node class (`Regex`) and precedence management.      |
| `compiler`           | Compilation      | Handles expression compilation, pattern generation, and execution (`RegexPattern`). |
| `elements`           | Atomic AST Nodes | Foundational building blocks like literals, anchors, character classes, and codes.  |
| `containers`         | Higher-Order AST | Structural combinators like sequences, alternations, groups, and quantifiers.       |
| `flags`              | Configuration    | Regular expression compilation flags (`Flag`).                                      |
| `presets`             | DSL Shortcuts    | Ready-to-use syntactic helpers and atomic aliases for clean expression building.    |
| `testing` | Testing | Assertion tool for patterns (`assert_pattern`). |
"""