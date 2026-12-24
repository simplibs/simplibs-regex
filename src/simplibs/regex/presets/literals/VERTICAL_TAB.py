from typing import Final
# Outers
from ...elements import Literal

VERTICAL_TAB: Final = Literal("\v")
r"""Regex expression matching a vertical tab character.

Matches the real vertical tab character (`\v`) exactly once — the character
itself, not a two-character escape text.

Example:
    VERTICAL_TAB
    # Matches: the single vertical tab character
    # Does not match: any other character
"""
