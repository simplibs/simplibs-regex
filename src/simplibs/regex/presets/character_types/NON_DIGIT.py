from typing import Final
# Outers
from ...elements import CharacterType, CharacterTypeKind


NON_DIGIT: Final = CharacterType(CharacterTypeKind.NON_DIGIT)
r"""Regex expression matching any character that is not a decimal digit.

Matches any character except decimal digits (`\D`).

Example:
    NON_DIGIT
    # Matches: "a", " ", "-"
    # Does not match: "5"
"""
