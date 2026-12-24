# Outers
from ...base_class import Regex
from ...containers import Lookaround, LookaroundDirection


def NEGATIVE_LOOKAHEAD(inner: Regex) -> Lookaround:
    """Build a regex expression matching a negative lookahead assertion.

    A zero-width negative lookahead assertion (`(?!...)`).

    Args:
        inner: The inner regex expression that must NOT follow the current position.

    Returns:
        A `Lookaround` node.

    Example:
        pattern = Sequence(Literal("foo"), NEGATIVE_LOOKAHEAD(Literal("bar")))
        # Matches: "foo" only if it is NOT followed by "bar"
    """
    return Lookaround(inner, direction=LookaroundDirection.AHEAD, negate=True)
