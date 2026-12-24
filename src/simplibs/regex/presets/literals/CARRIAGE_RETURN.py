from typing import Final
# Outers
from ...elements import Literal

CARRIAGE_RETURN: Final = Literal("\r")
r"""Regex expression matching a carriage return character.

Matches the real carriage return character (`\r`) exactly once — the character
itself, not a two-character escape text.

Example:
    CARRIAGE_RETURN
    # Matches: the single carriage return character
    # Does not match: any other character
"""
