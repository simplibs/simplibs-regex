from typing import Final
# Outers
from ...elements import Literal

FORM_FEED: Final = Literal("\f")
r"""Regex expression matching a form feed character.

Matches the real form feed character (`\f`) exactly once — the character
itself, not a two-character escape text.

Example:
    FORM_FEED
    # Matches: the single form feed character
    # Does not match: any other character
"""
