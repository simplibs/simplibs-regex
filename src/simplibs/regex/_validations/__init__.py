from .raise_param_invalid_type_error import raise_param_invalid_type_error


_DESIGN_NOTES = """
# Shared Validations Sub-Package

## Purpose
Guards used by more than one sub-package (`compiler`, `containers`, `elements`).

## Internal Components Registry

| Component                        | Type     | Description                                      |
| :------------------------------- | :------- | :----------------------------------------------- |
| `raise_param_invalid_type_error` | Function | `ParamError` for an argument of the wrong type.  |
"""
