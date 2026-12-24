from typing import Final
# Outers
from ...elements import Literal

NEWLINE: Final = Literal("\n")
r"""Regex expression matching a newline character.

Matches the real newline character (`\n`) exactly once — the character
itself, not a two-character escape text.

Example:
    NEWLINE
    # Matches: the single newline character
    # Does not match: any other character
"""
