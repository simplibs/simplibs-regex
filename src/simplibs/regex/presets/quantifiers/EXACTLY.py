# Outers
from ...base_class import Regex
from ...containers import Repeat


def EXACTLY(inner: Regex, count: int) -> Repeat:
    """Build a regex expression matching an exact count of occurrences.

    An exact number of repetitions (`...{count}`).

    Args:
        inner: The inner regex expression to repeat.
        count: The exact number of times the inner expression must repeat.

    Returns:
        A `Repeat` node.

    Example:
        pattern = EXACTLY(DIGIT, 3)
        # Matches: "123", "999"
        # Does not match: "12", "1234"
    """
    return Repeat(inner, min=count, max=count)
