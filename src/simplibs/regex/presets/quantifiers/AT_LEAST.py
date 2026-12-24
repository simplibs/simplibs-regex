# Outers
from ...base_class import Regex
from ...containers import Repeat, RepeatMode


def AT_LEAST(inner: Regex, count: int, *, mode: RepeatMode = RepeatMode.GREEDY) -> Repeat:
    """Build a regex expression matching a minimum number of occurrences.

    A minimum number of repetitions with no upper bound (`...{count,}`).

    Args:
        inner: The inner regex expression to repeat.
        count: The minimum required number of repetitions.
        mode: The backtracking behavior (greedy, lazy, or possessive).

    Returns:
        A `Repeat` node.

    Example:
        pattern = AT_LEAST(DIGIT, 2)
        # Matches: "12", "12345"
        # Does not match: "1"
    """
    return Repeat(inner, min=count, max=None, mode=mode)
