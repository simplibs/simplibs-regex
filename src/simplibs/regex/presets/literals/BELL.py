from typing import Final
# Outers
from ...elements import Literal

BELL: Final = Literal("\a")
r"""Regex expression matching a bell (alert) character.

Matches the real bell character (`\a`) exactly once — the character
itself, not a two-character escape text.

Example:
    BELL
    # Matches: the single bell character
    # Does not match: any other character
"""
