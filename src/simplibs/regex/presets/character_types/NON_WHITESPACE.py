from typing import Final
# Outers
from ...elements import CharacterType, CharacterTypeKind


NON_WHITESPACE: Final = CharacterType(CharacterTypeKind.NON_WHITESPACE)
r"""Regex expression matching any character that is not whitespace.

Matches any non-whitespace character (`\S`).

Example:
    NON_WHITESPACE
    # Matches: "a", "5", "!"
    # Does not match: " ", "\t", "\n"
"""
