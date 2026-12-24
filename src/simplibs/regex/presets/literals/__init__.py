from .TAB import TAB
from .NEWLINE import NEWLINE
from .CARRIAGE_RETURN import CARRIAGE_RETURN
from .FORM_FEED import FORM_FEED
from .VERTICAL_TAB import VERTICAL_TAB
from .BELL import BELL
from .BACKSLASH import BACKSLASH


_DESIGN_NOTES = """
# Literals Presets Sub-Package

## Purpose
Ready `Literals` nodes: each is one shared, immutable object built from the elements.

## Internal Components Registry

| Component | Type | Description |
| :-- | :-- | :-- |
| `TAB` | Preset | Matches the tab character. |
| `NEWLINE` | Preset | Matches the newline character. |
| `CARRIAGE_RETURN` | Preset | Matches the carriage return. |
| `FORM_FEED` | Preset | Matches the form feed. |
| `VERTICAL_TAB` | Preset | Matches the vertical tab. |
| `BELL` | Preset | Matches the bell character. |
| `BACKSLASH` | Preset | Matches a single backslash. |
"""
