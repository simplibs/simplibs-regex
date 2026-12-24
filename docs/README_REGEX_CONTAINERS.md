# 📦 `regex/containers` — Composable Pattern Containers

The `containers` package holds every node that combines *other* nodes into a larger
pattern — the connective tissue that turns individual atoms (`Literal`, `DIGIT`,
`Anchor`) into arbitrarily complex regexes. This is also where `Regex`'s two
composition operators (`+`, `|`) resolve to, and where every syntax *family* in
Python's `re` — quantifiers, groups, lookarounds — collapses into one parameterized
mechanism instead of one class per syntax variant.

```python
from ..base_class import Regex

class Sequence(Regex):
    ...
```

## A note on the "one mechanism, many syntaxes" pattern

Three containers here each unify what would otherwise be many separate constructs:
`Repeat` collapses 14 quantifier syntaxes (`*` `+` `?` `{n}` `{n,}` `{m,n}` ×
greedy/lazy/possessive) into `min`/`max`/`mode`; `Group` collapses 6 group syntaxes
(`()`, `(?:)`, `(?P<name>)`, `(?>)`, `(?flags:)`, `(?flags-flags:)`) into
`capturing`/`name`/`atomic`/`flags`/`flags_off`; `Lookaround` collapses 4 assertion
syntaxes into `direction`/`negate`. Every one of these three validates its own
parameter combinations at construction time — an invalid combination (a variable-length
lookbehind, a scoped-flag group that also tries to be named, a `flags_off` letter
Python's `re` never allows to be turned off) raises immediately, with a message naming
exactly what's wrong, rather than surfacing later as a cryptic `re.error`.

Every error below is also a [`SimplibsRegexError`](README_REGEX_EXCEPTIONS.md).

---

## 🧭 Table of Contents

* [`Sequence`](#sequence)
* [`Alternation`](#alternation)
* [`Repeat`](#repeat)
* [`Group`](#group)
* [`Lookaround`](#lookaround)
* [`Conditional`](#conditional)

[⬅️ Back to main README](../README.md#containers--composing-nodes)

---

### `Sequence`

Concatenation of nodes — node1 followed by node2 followed by ... — the container
behind the `+` operator. Rejects construction with zero nodes, and self-flattens any
nested `Sequence` passed among its arguments, so `a + b + c` produces one flat
`Sequence(a, b, c)` rather than a needlessly nested one.

**Parameters:**
* `*nodes` (*Regex*): One or more nodes. At least one is required.

**Raises:**
* `ParamError` (`REGEX_CONTAINER_NO_NODES_ERROR`, also a `ValueError`): no node is given.
* `ParamError` (`REGEX_NODE_NOT_REGEX_ERROR`, also a `TypeError`): an argument is not a `Regex`.

**Example usage:**
```python
Sequence(Literal("ab"), DIGIT)      # -> "ab\d"
Literal("ab") + DIGIT               # equivalent, via the + operator
```

**Under the hood** *(`to_pattern`)*:
```python
def to_pattern(self) -> str:
    return "".join(node.render(self._precedence) for node in self.nodes)
```

`fixed_length` sums every child's own fixed length, bailing to `None` the moment any
child is variable.

[▲ Back to top](#-table-of-contents)

---

### `Alternation`

Match any ONE of the given nodes — the container behind the `|` operator. Same
construction-time guard and self-flattening behavior as `Sequence`, mirrored for
`|`-chained expressions.

**Parameters:**
* `*nodes` (*Regex*): One or more nodes. At least one is required.

**Raises:**
* `ParamError` (`REGEX_CONTAINER_NO_NODES_ERROR`, also a `ValueError`): no node is given.
* `ParamError` (`REGEX_NODE_NOT_REGEX_ERROR`, also a `TypeError`): an argument is not a `Regex`.

**Example usage:**
```python
Alternation(Literal("cat"), Literal("dog"))   # -> "cat|dog"
Literal("cat") | Literal("dog")                # equivalent, via the | operator
```

**Under the hood** *(`to_pattern`)*:
```python
def to_pattern(self) -> str:
    return "|".join(node.render(self._precedence) for node in self.nodes)
```

`fixed_length` returns the shared length only if EVERY branch has the exact same
fixed length (Python's `re` accepts this shape inside a lookbehind — `(?<=cat|dog)`
is valid because both branches are 3 characters wide) — otherwise `None`.

[▲ Back to top](#-table-of-contents)

---

### `Repeat`

Repeats the inner node between `min` and `max` times — unifies all 14 Python `re`
quantifier syntaxes into one mechanism.

**Parameters:**
* `inner` (*Regex*): The node to repeat.
* `min` (*int*, keyword-only, default `0`): Minimum repetitions. Must be `>= 0`.
* `max` (*int | None*, keyword-only, default `None`): Maximum repetitions, or `None`
  for unbounded. Must be `>= min` if given.
* `mode` (*RepeatMode*, keyword-only, default `RepeatMode.GREEDY`): `GREEDY`, `LAZY`,
  or `POSSESSIVE` (3.11+).

**Raises:**
* `ParamError` (`REGEX_PARAM_INVALID_TYPE_ERROR`, also a `TypeError`): `inner` is not a `Regex`, `min` or `max` is not an `int` (a `bool` is refused too), or `mode` is not a `RepeatMode`.
* `ParamError` (`REGEX_REPEAT_MIN_NEGATIVE_ERROR`, also a `ValueError`): `min` is below `0`.
* `ParamError` (`REGEX_REPEAT_MAX_LESS_THAN_MIN_ERROR`, also a `ValueError`): `max` is below `min`.
* `ParamError` (`REGEX_REPEAT_INNER_NOT_REPEATABLE_ERROR`, also a `ValueError`): `inner` is a bare `Anchor`.

**Example usage:**
```python
Repeat(DIGIT, min=0, max=None)                        # -> "\d*"
Repeat(DIGIT, min=1, max=None, mode=RepeatMode.LAZY)   # -> "\d+?"
Repeat(Literal("ab"), min=3, max=3)                    # -> "(?:ab){3}"
```

**Under the hood** *(quantifier shorthand selection)*:
```python
def _build_quantifier(self) -> str:
    if self.min == 0 and self.max is None:
        return "*"
    if self.min == 1 and self.max is None:
        return "+"
    if self.min == 0 and self.max == 1:
        return "?"
    if self.min == self.max:
        return f"{{{self.min}}}"
    if self.max is None:
        return f"{{{self.min},}}"
    return f"{{{self.min},{self.max}}}"
```

A multi-character `Literal` passed as `inner` is automatically wrapped in `(?:...)`
(via `needs_wrap_for_repeat`) so the quantifier applies to the whole literal, not just
its last character. Any other inner that is not a single token (`Sequence`,
`Alternation`, another `Repeat`) is wrapped too, e.g.
`Repeat(Repeat(DIGIT), min=3, max=3)` -> `(?:\d*){3}`. An `Anchor` cannot be repeated directly (`re` rejects `^*` and `\b?` with
"nothing to repeat"), so `Repeat` raises on it; wrap it in a `Group` if you really need to.
`fixed_length` returns `min * inner_length` only when `min ==
max` and `inner` itself has a fixed length (with `{0}` always reporting `0`,
regardless of `inner`).

[▲ Back to top](#-table-of-contents)

---

### `Group`

A parenthesized group around `inner` — unifies 6 group syntaxes into one mechanism.

**Parameters:**
* `inner` (*Regex*): The node to group.
* `capturing` (*bool*, keyword-only, default `True`): Whether the group captures.
* `name` (*str | None*, keyword-only, default `None`): A capture-group name. Requires
  `capturing=True`.
* `atomic` (*bool*, keyword-only, default `False`): No backtracking into the group.
  Mutually exclusive with `name` and `flags`/`flags_off`.
* `flags` (*set[Flag] | frozenset[Flag] | None*, keyword-only): Flags scoped to `inner` only.
  Requires `capturing=False`. Mutually exclusive with `name`/`atomic`.
* `flags_off` (*set[Flag] | frozenset[Flag] | None*, keyword-only): Flags explicitly turned off
  inside the scope. Works with or without `flags`, needs `capturing=False`, and may only contain
  `IGNORECASE`, `MULTILINE`, `DOTALL`, `VERBOSE` — Python's `re` never allows `ASCII`
  or `UNICODE` to be turned off.
  The same flag cannot be present in both `flags` and `flags_off`. 
  `ASCII` and `UNICODE` cannot be combined within `flags`.

**Raises:**
* `ParamError` (`REGEX_PARAM_INVALID_TYPE_ERROR`, also a `TypeError`): an argument has the wrong type.
* `ParamError` (`REGEX_PARAM_NOT_IDENTIFIER_ERROR`, also a `ValueError`): `name` is not a valid identifier.
* `ParamError` (`REGEX_GROUP_NAME_REQUIRES_CAPTURING_ERROR`, also a `ValueError`): `name` with `capturing=False`.
* `ParamError` (`REGEX_GROUP_ATOMIC_AND_NAME_CONFLICT_ERROR`, also a `ValueError`): `atomic` with `name`.
* `ParamError` (`REGEX_GROUP_ATOMIC_AND_FLAGS_CONFLICT_ERROR`, also a `ValueError`): `atomic` with flags.
* `ParamError` (`REGEX_GROUP_NAME_AND_FLAGS_CONFLICT_ERROR`, also a `ValueError`): `name` with flags.
* `ParamError` (`REGEX_GROUP_FLAGS_REQUIRE_NON_CAPTURING_ERROR`, also a `ValueError`): flags without `capturing=False`.
* `ParamError` (`REGEX_GROUP_FLAGS_OVERLAP_ERROR`, also a `ValueError`): the same flag in `flags` and `flags_off`.
* `ParamError` (`REGEX_GROUP_ASCII_UNICODE_CONFLICT_ERROR`, also a `ValueError`): `ASCII` together with `UNICODE`.
* `ParamError` (`REGEX_GROUP_FLAGS_OFF_RESTRICTED_ERROR`, also a `ValueError`): `flags_off` holds `ASCII` or `UNICODE`.

**Example usage:**
```python
Group(DIGIT)                                    # -> "(\d)"
Group(DIGIT, capturing=False)                    # -> "(?:\d)"
Group(DIGIT, name="year")                        # -> "(?P<year>\d)"
Group(DIGIT, atomic=True)                        # -> "(?>\d)"
Group(DIGIT, capturing=False, flags={Flag.IGNORECASE})   # -> "(?i:\d)"
```

**Under the hood** *(opening-syntax selection)*:
```python
def _build_opening(self) -> str:
    # 1. Atomic group.
    if self.atomic:
        return "(?>"

    # 2. Named (always capturing).
    if self.name is not None:
        return f"(?P<{self.name}>"

    # 3. Scoped flags (always non-capturing).
    if self.flags or self.flags_off:
        on_letters = "".join(sorted(f.value for f in self.flags))
        off_letters = "".join(sorted(f.value for f in self.flags_off))
        suffix = f"-{off_letters}" if off_letters else ""
        return f"(?{on_letters}{suffix}:"

    # 4. Plain non-capturing.
    if not self.capturing:
        return "(?:"

    # 5. Plain capturing (the default).
    return "("
```

`fixed_length` is pure delegation to `inner.fixed_length()` — a group is transparent
to match width regardless of capturing/flag behavior. See
[`README_REGEX_FLAGS`](README_REGEX_FLAGS.md) for the full `Flag` reference and
restrictions.

[▲ Back to top](#-table-of-contents)

---

### `Lookaround`

Zero-width assertion that `inner` does (or does not) match at the current position —
unifies all 4 lookaround syntaxes into one mechanism.

**Parameters:**
* `inner` (*Regex*): The node to assert.
* `direction` (*LookaroundDirection*, keyword-only): `AHEAD` or `BEHIND`.
* `negate` (*bool*, keyword-only, default `False`): Negates the assertion.

**Example usage:**
```python
Lookaround(DIGIT, direction=LookaroundDirection.AHEAD)            # -> "(?=\d)"
Lookaround(Literal("USD"), direction=LookaroundDirection.BEHIND)  # -> "(?<=USD)"
```

**Raises:**
* `ParamError` (`REGEX_PARAM_INVALID_TYPE_ERROR`, also a `TypeError`): `inner` is not a `Regex`, `direction` is not a `LookaroundDirection`, or `negate` is not a `bool`.
* `ParamError` (`REGEX_LOOKAROUND_VARIABLE_LENGTH_LOOKBEHIND_ERROR`, also a `ValueError`): `direction=BEHIND` and `inner.fixed_length()` is `None`.

```python
LOOKBEHIND(ZERO_OR_MORE(DIGIT))   # -> raises: the inner pattern has no fixed length
LOOKBEHIND(Alternation(Literal("cat"), Literal("dog")))  # -> OK: both 3 chars wide
```

`fixed_length` is unconditionally `0` — every lookaround, like `Anchor`, consumes no
characters regardless of what `inner` matches against.

[▲ Back to top](#-table-of-contents)

---

### `Conditional`

Matches `yes` if the referenced group participated in the match so far, otherwise
matches `no` (or nothing, if `no` is omitted).

**Parameters:**
* `id_or_name` (*int | str*): The group to check — a 1-based numeric id or a name.
* `yes` (*Regex*): The branch to match if the group participated.
* `no` (*Regex | None*, default `None`): The branch to match otherwise.

**Raises:**
* `ParamError` (`REGEX_PARAM_INVALID_TYPE_ERROR`, also a `TypeError`): `yes` or `no` is not a `Regex`.
* `ParamError` (`REGEX_CONDITIONAL_INVALID_ID_TYPE_ERROR`, also a `TypeError`): `id_or_name` is neither an `int` nor a `str`.
* `ParamError` (`REGEX_CONDITIONAL_INVALID_NUMERIC_ID_ERROR`, also a `ValueError`): the number is below `1`.
* `ParamError` (`REGEX_PARAM_NOT_IDENTIFIER_ERROR`, also a `ValueError`): the name is not a valid identifier.

**Example usage:**
```python
Conditional(1, Literal("a"), Literal("b"))   # -> "(?(1)a|b)"
Conditional("quoted", Literal('"'))          # -> "(?(quoted)\")"
```

A `yes`/`no` branch that is a `Sequence` or `Alternation` is wrapped in `(?:...)`, since
`re` allows only two branches: `Conditional(1, Literal("a") | Literal("b"))` ->
`(?(1)(?:a|b))`.

Unlike `Repeat`/`Group`/`Lookaround`, this has only one real syntax shape (with or
without a `no` branch), so it needs no internal mode enum — `no: Regex | None = None`
already captures the one variation point. `fixed_length` returns `None` when `no` is
omitted (the construct is, in effect, optional), or the shared length when both
branches agree — mirroring `Alternation`'s own rule.

[▲ Back to top](#-table-of-contents)

---

[⬅️ Back to main README](../README.md#containers--composing-nodes)
