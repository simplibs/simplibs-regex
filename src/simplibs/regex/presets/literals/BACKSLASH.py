from typing import Final
# Outers
from ...elements import Literal

BACKSLASH: Final = Literal("\\")
r"""Regex expression matching a literal backslash character.

Matches the real backslash character (`\`) exactly once — the character
itself, not a two-character escape text.

Example:
    BACKSLASH
    # Matches: the single backslash character
    # Does not match: any other character
"""
