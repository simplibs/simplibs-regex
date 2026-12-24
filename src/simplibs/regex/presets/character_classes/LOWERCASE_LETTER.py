from typing import Final
# Outers
from ...elements import CharacterClass, CharacterRange

LOWERCASE_LETTER: Final = CharacterClass(CharacterRange("a", "z"))
"""Regex expression matching a single lowercase ASCII letter.

Matches one character from `a` to `z` (`[a-z]`).

Example:
    LOWERCASE_LETTER
    # Matches: "a", "z"
    # Does not match: "A", "5", "é"
"""
