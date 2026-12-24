from typing import Final
# Outers
from ...elements import Anchor, AnchorKind


END: Final = Anchor(AnchorKind.END)
"""Regex expression matching the end of a line.

Matches the position at the end of a line (`$`), respecting multiline mode.
Without MULTILINE it matches at the end of the string and also just
before a final newline; use `END_STRING` for the strict end of the text.

Example:
    END
    # Matches end of any line in multiline text
"""
