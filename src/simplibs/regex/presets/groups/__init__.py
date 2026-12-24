from .NAMED_GROUP import NAMED_GROUP
from .NON_CAPTURING import NON_CAPTURING
from .ATOMIC_GROUP import ATOMIC_GROUP
from .WITH_FLAGS import WITH_FLAGS
from .CASE_INSENSITIVE import CASE_INSENSITIVE
from .VERBOSE_GROUP import VERBOSE_GROUP


_DESIGN_NOTES = """
# Groups Presets Sub-Package

## Purpose
Provides structural group helpers (named, non-capturing, atomic and scoped-flag groups) built on top of the underlying `Group` container.

## Internal Components Registry

| Component       | Type   | Description                                           |
| :-------------- | :----- | :---------------------------------------------------- |
| `NAMED_GROUP`   | Preset | Builds a named capturing group (`(?P<name>...)`).     |
| `NON_CAPTURING` | Preset | Builds a non-capturing group (`(?:...)`).             |
| `ATOMIC_GROUP`  | Preset | Builds an atomic non-backtracking group (`(?>...)`).  |
| `CASE_INSENSITIVE`| Preset | Matches `inner` ignoring case (`(?i:...)`). |
| `VERBOSE_GROUP` | Preset | Matches `inner` in verbose mode (`(?x:...)`). |
| `WITH_FLAGS`    | Preset | Matches `inner` with scoped inline flags. |
"""