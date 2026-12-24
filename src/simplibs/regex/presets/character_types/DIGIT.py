from typing import Final
# Outers
from ...elements import CharacterType, CharacterTypeKind


DIGIT: Final = CharacterType(CharacterTypeKind.DIGIT)
r"""Regex expression matching a single decimal digit.

Matches any Unicode decimal digit (`\d`): `0`-`9` and digits of other
scripts. Compile with the ASCII flag to restrict it to `0`-`9`.

Example:
    DIGIT
    # Matches: "5", "0"
    # Does not match: "a", " "
"""
