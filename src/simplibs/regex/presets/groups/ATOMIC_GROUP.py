# Outers
from ...base_class import Regex
from ...containers import Group


def ATOMIC_GROUP(inner: Regex) -> Group:
    """Build a regex expression matching an atomic group.

    An independent sub-expression that prevents backtracking once matched (`(?>...)`).

    Args:
        inner: The inner regex expression to evaluate atomically.

    Returns:
        A `Group` node.

    Example:
        pattern = ATOMIC_GROUP(Sequence(DIGIT, DIGIT))
        # Matches: two digits, discarding intermediate backtracking states
    """
    return Group(inner, atomic=True)
