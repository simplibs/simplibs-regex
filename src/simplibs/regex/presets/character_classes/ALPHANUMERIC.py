from typing import Final
# Outers
from ...elements import CharacterClass, CharacterRange

ALPHANUMERIC: Final = CharacterClass(CharacterRange("a", "z"), CharacterRange("A", "Z"), CharacterRange("0", "9"))
"""Regex expression matching a single ASCII letter or digit.

Matches one ASCII letter or digit (`[a-zA-Z0-9]`); no underscore, no non-ASCII digits.

Example:
    ALPHANUMERIC
    # Matches: "a", "Z", "5"
    # Does not match: "_", "-", "é"
"""
