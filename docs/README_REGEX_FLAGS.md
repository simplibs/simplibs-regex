# 🚩 `regex/flags` — Inline & Compile-Time Regex Flags

The `flags` package holds a single `Enum`, `Flag` — the six inline regex flags
Python's `re` recognizes, usable either scoped to one `Group` (`flags=`/`flags_off=`)
or globally at `RegexPattern.compile()` time. `Flag` is deliberately NOT a `Regex`
node itself: a flag has no `to_pattern`/`fixed_length` of its own, it only ever
appears as a *parameter* to something else.

```python
from enum import Enum


class Flag(Enum):
    ...
```

Every error below is also a [`SimplibsRegexError`](README_REGEX_EXCEPTIONS.md).

---

## 🧭 Table of Contents

* [`Flag`](#flag)
* [Restrictions](#restrictions)

[⬅️ Back to main README](../README.md#flags--inline--compile-time-flags)

---

### `Flag`

**Members and inline letters:**

| Member       | Letter | `re` module flag |
|--------------|--------|------------------|
| `ASCII`      | `a`    | `re.ASCII`       |
| `IGNORECASE` | `i`    | `re.IGNORECASE`  |
| `MULTILINE`  | `m`    | `re.MULTILINE`   |
| `DOTALL`     | `s`    | `re.DOTALL`      |
| `UNICODE`    | `u`    | `re.UNICODE`     |
| `VERBOSE`    | `x`    | `re.VERBOSE`     |

**Properties:**
* `.re_flag` (*re.RegexFlag*): The corresponding `re` module flag — used by
  `RegexPattern` to OR every requested `Flag` together for top-level compilation.

**Example usage:**
```python
Group(DIGIT, capturing=False, flags={Flag.IGNORECASE})   # -> "(?i:\d)"
RegexPattern(DIGIT, flags=frozenset({Flag.MULTILINE}))
```

`re.DEBUG` and `re.NOFLAG` are deliberately excluded — `DEBUG` has no inline form at
all, and `NOFLAG` is just the value `0`, never something a caller composes with
others.

[▲ Back to top](#-table-of-contents)

---

## Restrictions

`Group` checks these when it is built, so a refused combination never reaches `re.compile()`:

* **Only `IGNORECASE`, `MULTILINE`, `DOTALL`, `VERBOSE` can be turned off** with `flags_off`. Python's `re` never
  turns off `ASCII` or `UNICODE`.
* **One flag cannot be turned on and off** in the same group.
* **`ASCII` and `UNICODE` cannot be enabled together.**

`flags_off` works with or without `flags`.

```python
Group(DIGIT, capturing=False, flags_off={Flag.MULTILINE})   # -> "(?-m:\d)"
Group(DIGIT, capturing=False, flags_off={Flag.ASCII})       # -> raises: ASCII can never be turned off
```

`RegexPattern` takes its top-level flags as they are: a combination that `re.compile` refuses (`ASCII` with `UNICODE`) is
reported as `REGEX_COMPILER_INVALID_PATTERN_ERROR`.

[▲ Back to top](#-table-of-contents)

---

[⬅️ Back to main README](../README.md#flags--inline--compile-time-flags)
