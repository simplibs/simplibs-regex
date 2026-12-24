# Outers
from ...base_class import Regex
from ...containers import Group


def NON_CAPTURING(inner: Regex) -> Group:
    """Build a regex expression matching a non-capturing group.

    A group that controls precedence without saving the matched text (`(?:...)`).

    Args:
        inner: The inner regex expression to group without capturing.

    Returns:
        A `Group` node.

    Example:
        pattern = NON_CAPTURING(Sequence(Literal("a"), Literal("b")))
        # Matches: "ab" as a combined unit without creating a capture group
    """
    return Group(inner, capturing=False)
