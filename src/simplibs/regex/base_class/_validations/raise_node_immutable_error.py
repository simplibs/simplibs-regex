from typing import Any, NoReturn
from simplibs.exception import ParamError
# Outers
from ...exceptions import SimplibsRegexError


def raise_node_immutable_error(
    node: Any,
    name: str,
) -> NoReturn:
    """Raise a ParamError when an attribute of a built node is changed or deleted.

    Args:
        node: The node somebody tried to change.
        name: The attribute name.

    Raises:
        ParamError: Always (also catchable as `SimplibsRegexError` and `AttributeError`).
    """
    node_type = type(node).__name__

    raise ParamError(
        error_name="REGEX_NODE_IMMUTABLE_ERROR",
        label=name,
        expected="a node that stays unchanged after construction",
        value=node_type,
        problem=(
            f"Attribute '{name}' of a {node_type} node cannot be changed or deleted.",
            "Nodes are shared between patterns (presets are single objects), so a change would reach all of them.",
        ),
        how_to_fix="Build a new node with the values you need.",
        exception=(SimplibsRegexError, AttributeError),
    )


_DESIGN_NOTES = """
# raise_node_immutable_error — Immutability Guard

## Purpose
Raised by `Regex.__setattr__` and `Regex.__delattr__`. It is also an
`AttributeError`, what Python raises for an attribute that cannot be set.
"""
