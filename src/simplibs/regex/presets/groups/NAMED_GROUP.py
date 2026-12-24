# Outers
from ...base_class import Regex
from ...containers import Group


def NAMED_GROUP(inner: Regex, name: str) -> Group:
    """Build a regex expression matching a named capturing group.

    A capturing group with a specific name (`(?P<name>...)`).

    Args:
        inner: The inner regex expression to be captured.
        name: The name assigned to the capturing group.

    Returns:
        A `Group` node.

    Example:
        pattern = NAMED_GROUP(DIGIT, "code")
        # Matches: captures decimal digit into group "code"
    """
    return Group(inner, name=name)
