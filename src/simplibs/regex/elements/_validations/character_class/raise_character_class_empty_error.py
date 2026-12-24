from typing import NoReturn
from simplibs.exception import ParamError
# Outers
from ....exceptions import SimplibsRegexError


def raise_character_class_empty_error() -> NoReturn:
    """Raise a structured ParamError when a CharacterClass has no items."""
    raise ParamError(
        error_name="REGEX_CHARACTER_CLASS_EMPTY_ERROR",
        label="items",
        value="()",
        problem=(
            "A character class (`[...]`) cannot be empty.",
            "Python's regex engine requires at least one character or item inside a character class.",
        ),
        expected="At least one valid regex item (e.g., Literal, CharacterType, CharacterRange).",
        how_to_fix=(
            "Provide one or more items to include in the character class.",
            "Example: CharacterClass(Literal('a'), Literal('b'))",
        ),
        exception=(SimplibsRegexError, ValueError),
    )


_DESIGN_NOTES = """
# raise_character_class_empty_error — Empty Character Class Guard

## Purpose
Guards CharacterClass against being constructed with zero items.
"""