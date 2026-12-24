from typing import Final
# Outers
from ...elements import AnyCharacter


ANY: Final = AnyCharacter()
r"""Regex expression matching any single character.

Matches any character except a newline (`.`); with the DOTALL flag
it matches a newline too.

Example:
    ANY
    # Matches: "a", "5", " ", "!"
    # Does not match: "\n" (without DOTALL)
"""
