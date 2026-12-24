from typing import Final
# Outers
from ...elements import Literal

TAB: Final = Literal("\t")
r"""Regex expression matching a tab character.

Matches the real tab character (`\t`) exactly once — the character
itself, not a two-character escape text.

Example:
    TAB
    # Matches: the single tab character
    # Does not match: any other character
"""
