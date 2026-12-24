from typing import Final
# Outers
from ...elements import CharacterType, CharacterTypeKind


NON_WORD_CHARACTER: Final = CharacterType(CharacterTypeKind.NON_WORD_CHARACTER)
r"""Regex expression matching any character that is not a word character.

Matches any non-word character (`\W`).

Example:
    NON_WORD_CHARACTER
    # Matches: " ", "-", "!"
    # Does not match: "a", "5", "_"
"""
