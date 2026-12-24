from typing import Final
# Outers
from ...elements import Anchor, AnchorKind

END_STRING: Final = Anchor(AnchorKind.END_STRING)
r"""Regex expression matching the absolute end of the string.

Matches the absolute end of the entire text (`\Z`), unaffected by multiline mode.

Example:
    END_STRING
    # Matches only at the very end of the string
"""
