from .SimplibsRegexError import SimplibsRegexError


__all__ = ["SimplibsRegexError"]


_DESIGN_NOTES = """
# Exceptions Sub-Package

## Purpose
Holds the exception types that belong to the library as a whole.

## Internal Components Registry

| Component             | Type  | Description                                   |
| :-------------------- | :---- | :-------------------------------------------- |
| `SimplibsRegexError`  | Class | Origin marker mixed into every error card.    |
"""
