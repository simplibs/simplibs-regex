from typing import Final
# Outers
from ...elements import CharacterType, CharacterTypeKind


WORD_CHARACTER: Final = CharacterType(CharacterTypeKind.WORD_CHARACTER)
r"""Regex expression matching a word character.

Matches any Unicode letter, digit, or underscore (`\w`). Under the ASCII
flag only `a-z`, `A-Z`, `0-9` and `_`.

Example:
    WORD_CHARACTER
    # Matches: "a", "Z", "9", "_"
    # Does not match: " ", "-", "!"
"""
