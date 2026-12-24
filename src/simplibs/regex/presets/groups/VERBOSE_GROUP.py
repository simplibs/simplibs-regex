# Outers
from ...base_class import Regex
from ...containers import Group
from ...flags import Flag

def VERBOSE_GROUP(inner: Regex) -> Group:
    """Build a regex expression matching `inner` in verbose mode.

    A non-capturing group with the `VERBOSE` flag scoped to `inner` only (`(?x:...)`).
    Whitespace and `#` of a `Literal` inside are escaped, so verbose mode
    never swallows them.

    Args:
        inner: The inner regex expression the flag applies to.

    Returns:
        A `Group` node.

    Example:
        pattern = VERBOSE_GROUP(Literal("a b"))
        # Matches: "a b" (the escaped space is kept)
    """
    return Group(inner, capturing=False, flags=frozenset({Flag.VERBOSE}))
