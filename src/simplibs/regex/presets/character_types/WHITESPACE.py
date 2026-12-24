from typing import Final
# Outers
from ...elements import CharacterType, CharacterTypeKind


WHITESPACE: Final = CharacterType(CharacterTypeKind.WHITESPACE)
r"""Regex expression matching a whitespace character.

Matches any whitespace character like space, tab, or newline (`\s`).

Example:
    WHITESPACE
    # Matches: " ", "\t", "\n"
    # Does not match: "a", "5"
"""
