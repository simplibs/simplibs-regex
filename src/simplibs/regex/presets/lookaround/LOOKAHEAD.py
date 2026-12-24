# Outers
from ...base_class import Regex
from ...containers import Lookaround, LookaroundDirection


def LOOKAHEAD(inner: Regex) -> Lookaround:
    """Build a regex expression matching a positive lookahead assertion.

    A zero-width positive lookahead assertion (`(?=...)`).

    Args:
        inner: The inner regex expression that must follow the current position.

    Returns:
        A `Lookaround` node.

    Example:
        pattern = Sequence(Literal("foo"), LOOKAHEAD(Literal("bar")))
        # Matches: "foo" only if it is followed by "bar"
    """
    return Lookaround(inner, direction=LookaroundDirection.AHEAD)
