from .raise_invalid_pattern_error import raise_invalid_pattern_error


_DESIGN_NOTES = """
# Pattern Validations Sub-Package

## Purpose
Provides structured exception emission helpers for RegexPattern validation.

## Internal Components Registry

| Component                                   | Type     | Description                                                                     |
| :------------------------------------------ | :------- | :------------------------------------------------------------------------------ |
| `raise_invalid_pattern_error`               | Function | Emits structured validation error when regex compilation fails (`re.error`).    |
"""