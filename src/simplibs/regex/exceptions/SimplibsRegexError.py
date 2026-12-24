class SimplibsRegexError(Exception):
    """Marks every exception raised by simplibs-regex.

    It is mixed into each error card the library raises, so a caller can catch
    everything that came from this library with one `except SimplibsRegexError`,
    next to the card's own class (`ParamError`, `ValidationError`) and the
    exception it wraps (`TypeError`, `ValueError`, `AttributeError`, `re.error`).
    """


_DESIGN_NOTES = """
# SimplibsRegexError — Origin Marker of simplibs-regex

## Purpose
A tag that says "this exception came from simplibs-regex". It lets a caller
tell the library's exceptions from any other and catch them in one place.

## A marker, not a card
It inherits only from `Exception` and has no body. The cards already carry the
logic of `simplibs-exception`, and `except SimpleError` catches the whole
ecosystem.

## Composed into every card
Each card is raised with `exception=(SimplibsRegexError, <builtin or caught>)`,
which needs `simplibs-exception>=1.3.0`. The marker is always the first element;
`tests/exceptions/test_SimplibsRegexError.py` relies on that rule to find a card
that was written without it.

## What it does not mark
Errors raised by `re` itself while a compiled pattern is being used (a wrong
text type passed to `search`, a bad replacement template) and the
`AssertionError` of `assert_pattern` stay native.
"""
