from typing import Final
# Outers
from ...elements import CharacterClass, CharacterRange

UPPERCASE_LETTER: Final = CharacterClass(CharacterRange("A", "Z"))
"""Regex expression matching a single uppercase ASCII letter.

Matches one character from `A` to `Z` (`[A-Z]`).

Example:
    UPPERCASE_LETTER
    # Matches: "A", "Z"
    # Does not match: "a", "5"
"""
