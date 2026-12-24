from typing import Final
# Outers
from ...elements import Anchor, AnchorKind


START_STRING: Final = Anchor(AnchorKind.START_STRING)
r"""Regex expression matching the absolute start of the string.

Matches the absolute start of the entire text (`\A`), unaffected by multiline mode.

Example:
    START_STRING
    # Matches only at the very beginning of the string
"""
