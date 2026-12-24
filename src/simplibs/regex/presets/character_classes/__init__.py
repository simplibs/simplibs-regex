from .ALPHANUMERIC import ALPHANUMERIC
from .HEX_DIGIT import HEX_DIGIT
from .LETTER import LETTER
from .LOWERCASE_LETTER import LOWERCASE_LETTER
from .UPPERCASE_LETTER import UPPERCASE_LETTER


_DESIGN_NOTES = """
# Character Classes Presets Sub-Package

## Purpose
Ready `Character Classes` nodes: each is one shared, immutable object built from the elements.

## Internal Components Registry

| Component | Type | Description |
| :-- | :-- | :-- |
| `LETTER` | Preset | Matches one ASCII letter. |
| `LOWERCASE_LETTER` | Preset | Matches one lowercase ASCII letter. |
| `UPPERCASE_LETTER` | Preset | Matches one uppercase ASCII letter. |
| `ALPHANUMERIC` | Preset | Matches one ASCII letter or digit. |
| `HEX_DIGIT` | Preset | Matches one hexadecimal digit. |
"""
