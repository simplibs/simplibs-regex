from typing import Final
# Outers
from ...elements import Anchor, AnchorKind


NON_WORD_BOUNDARY: Final = Anchor(AnchorKind.NON_WORD_BOUNDARY)
r"""Regex expression matching a non-word boundary.

Matches a zero-width position that is not a word boundary (`\B`).

Example:
    NON_WORD_BOUNDARY
    # Matches positions inside words (e.g. between 'y' and 't' in 'Python')
"""
