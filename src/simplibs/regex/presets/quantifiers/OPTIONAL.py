# Outers
from ...base_class import Regex
from ...containers import Repeat


def OPTIONAL(inner: Regex) -> Repeat:
    """Build a regex expression matching zero or one occurrence of the inner pattern.

    Zero or one occurrence of the inner node (`...?`).

    Args:
        inner: The inner regex expression to make optional.

    Returns:
        A `Repeat` node.

    Example:
        pattern = OPTIONAL(Literal("s"))
        # Matches: "s" or an empty string
    """
    return Repeat(inner, min=0, max=1)
