# Outers
from ...base_class import Regex
from ...containers import Lookaround, LookaroundDirection


def LOOKBEHIND(inner: Regex) -> Lookaround:
    """Build a regex expression matching a positive lookbehind assertion.

    A zero-width positive lookbehind assertion (`(?<=...)`).

    Args:
        inner: The inner regex expression that must precede the current position (must have a fixed length).

    Returns:
        A `Lookaround` node.

    Example:
        pattern = Sequence(LOOKBEHIND(Literal("foo")), Literal("bar"))
        # Matches: "bar" only if it is preceded by "foo"
    """
    return Lookaround(inner, direction=LookaroundDirection.BEHIND)
