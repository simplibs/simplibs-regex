# Outers
from ...base_class import Regex
from ...containers import Lookaround, LookaroundDirection


def NEGATIVE_LOOKBEHIND(inner: Regex) -> Lookaround:
    """Build a regex expression matching a negative lookbehind assertion.

    A zero-width negative lookbehind assertion (`(?<!...)`).

    Args:
        inner: The inner regex expression that must NOT precede the current position (must have a fixed length).

    Returns:
        A `Lookaround` node.

    Example:
        pattern = Sequence(NEGATIVE_LOOKBEHIND(Literal("foo")), Literal("bar"))
        # Matches: "bar" only if it is NOT preceded by "foo"
    """
    return Lookaround(inner, direction=LookaroundDirection.BEHIND, negate=True)
