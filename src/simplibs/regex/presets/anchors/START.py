from typing import Final
# Outers
from ...elements import Anchor, AnchorKind


START: Final = Anchor(AnchorKind.START)
"""Regex expression matching the start of a line.

Matches the position at the start of a line (`^`), respecting multiline mode.

Example:
    START
    # Matches start of any line in multiline text
"""
