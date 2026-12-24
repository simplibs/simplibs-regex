from typing import Final
# Outers
from ...elements import CharacterClass, CharacterRange

LETTER: Final = CharacterClass(CharacterRange("a", "z"), CharacterRange("A", "Z"))
"""Regex expression matching a single ASCII letter.

Matches one lowercase or uppercase ASCII letter (`[a-zA-Z]`).

Example:
    LETTER
    # Matches: "a", "Z"
    # Does not match: "5", "_", "é"
"""
