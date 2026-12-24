# Outers
from ...base_class import Regex
from ...containers import Group
from ...flags import Flag

def WITH_FLAGS(inner: Regex, *flags: Flag) -> Group:
    """Build a regex expression matching `inner` with scoped inline flags.

    A non-capturing group with flags scoped to `inner` only (`(?flags:...)`).
    Generic fallback for any flag combination without its own named preset.

    Args:
        inner: The inner regex expression the flags apply to.
        *flags: The flags to switch on inside the group.

    Returns:
        A `Group` node.

    Example:
        pattern = WITH_FLAGS(ONE_OR_MORE(DIGIT), Flag.MULTILINE, Flag.DOTALL)
        # Matches: digits, with MULTILINE and DOTALL active inside the group only
    """
    return Group(inner, capturing=False, flags=frozenset(flags))
