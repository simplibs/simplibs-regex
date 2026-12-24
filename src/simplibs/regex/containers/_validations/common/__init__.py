from .raise_node_not_regex_error import raise_node_not_regex_error
from .raise_no_nodes_error import raise_no_nodes_error
from .raise_param_not_identifier_error import raise_param_not_identifier_error


_DESIGN_NOTES = """
# Common Container Validations Sub-Package

## Purpose
Provides shared helper functions for validating general parameters and empty inputs in containers.

## Internal Components Registry

| Component                         | Type     | Description                                                                     |
| :-------------------------------- | :------- | :------------------------------------------------------------------------------ |
| `raise_no_nodes_error`            | Function | Raises a ParamError if the container is called with zero nodes.      |
| `raise_param_not_identifier_error`| Function | Raises a ParamError if the string parameter does not meet Python identifier rules. |
| `raise_node_not_regex_error` | Function | A container item that is not a `Regex` node. |
"""