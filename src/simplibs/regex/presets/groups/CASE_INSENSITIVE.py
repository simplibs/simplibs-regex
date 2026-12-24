# Outers
from ...base_class import Regex
from ...containers import Group
from ...flags import Flag

def CASE_INSENSITIVE(inner: Regex) -> Group:
    """Build a regex expression matching `inner` with case-insensitive matching.

    A non-capturing group with the `IGNORECASE` flag scoped to `inner` only (`(?i:...)`).

    Args:
        inner: The inner regex expression the flag applies to.

    Returns:
        A `Group` node.

    Example:
        pattern = CASE_INSENSITIVE(Literal("ab"))
        # Matches: "ab", "AB", "aB"
    """
    return Group(inner, capturing=False, flags=frozenset({Flag.IGNORECASE}))
