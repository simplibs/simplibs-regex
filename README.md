# 🧬 `simplibs-regex`

[![PyPI](https://img.shields.io/pypi/v/simplibs-regex)](https://pypi.org/project/simplibs-regex/)
[![Python](https://img.shields.io/badge/python-3.11%2B-blue)](https://www.python.org/downloads/)
[![Licence](https://img.shields.io/badge/licence-MIT-green)](https://github.com/simplibs/simplibs-regex/blob/main/LICENSE)
[![tests](https://github.com/simplibs/simplibs-regex/actions/workflows/tests.yml/badge.svg)](https://github.com/simplibs/simplibs-regex/actions)

**Compose regular expressions as Python code — no regex syntax required.**

A lightweight Python library that lets you build regular expressions out of small,
composable `Regex` objects instead of a raw pattern string. Nodes combine with plain
Python operators (`+`, `|`) and constructors, each syntax *family* of Python's `re`
(quantifiers, groups, lookarounds) collapses into one parameterized mechanism, and the
whole tree compiles to a real, ordinary `re.Pattern` when you are done.

```python
from simplibs.regex import DIGIT, NAMED_GROUP, ONE_OR_MORE, Literal, RegexPattern

year = NAMED_GROUP(ONE_OR_MORE(DIGIT), "year")     # a named piece you can reuse
pattern = RegexPattern(Literal("born: ") + year)

pattern.search("born: 2026 in Prague").group("year")   # -> "2026"
```

> `simplibs-regex` follows the same architectural pattern as
> [`simplibs-rules`](https://pypi.org/project/simplibs-rules/) (a base class,
> composable containers and presets). If that one is familiar, this library's shape will be too.

---

## 🧭 The Core Philosophy

Writing a raw regex string means holding a terse, write-only syntax in your head at once:
precedence rules, six different group syntaxes, escape sequences that mean different
things inside `[...]` than outside it. `simplibs-regex` takes those traps seriously:

* **Objects, not a string.** Each node is named, typed and validated, and nodes compose with `+` and `|`.
* **One mechanism per family.** Fourteen quantifier spellings are one `Repeat`, six group spellings one `Group`,
  four lookaround spellings one `Lookaround`.
* **Refused early.** An invalid combination is rejected when you build it, not later inside `re.compile()`.
* **Wrapping only when needed.** Precedence decides where `(?:...)` goes, so you never count parentheses.
* **Built once, never changed.** Nodes are immutable, so a shared preset is safe in any number of patterns.
* **Errors that explain.** Every error names the parameter, what was expected and how to fix it.

```python
from simplibs.regex import DIGIT, ZERO_OR_MORE, LOOKBEHIND

LOOKBEHIND(ZERO_OR_MORE(DIGIT))   # -> raises: a lookbehind needs a fixed length
```

---

## 📦 Installation

```bash
pip install simplibs-regex
```

Requires Python 3.11+. The only runtime dependency (installed automatically) is
[`simplibs-exception`](https://pypi.org/project/simplibs-exception/), used for the error cards.
The test helper in `simplibs.regex.testing` needs pytest: `pip install simplibs-regex[testing]`.

> ⚠️ **Migration note (1.0.0).** All error names now start with `REGEX_` and `Flag.LOCALE` is gone.
> See the [CHANGELOG](https://github.com/simplibs/simplibs-regex/blob/main/CHANGELOG.md).

---

## 🚀 Quick Start in 60 Seconds

### Level 1: Build a tree, get a pattern string

```python
from simplibs.regex import DIGIT, ONE_OR_MORE, Literal

phone = Literal("+1-") + ONE_OR_MORE(DIGIT)
phone.to_pattern()   # -> '\\+1\\-\\d+'
```

### Level 2: Compile and use it like any `re.Pattern`

```python
from simplibs.regex import DIGIT, ONE_OR_MORE, Literal, RegexPattern

pattern = RegexPattern(Literal("+1-") + ONE_OR_MORE(DIGIT))
pattern.findall("+1-111 and +1-222")   # -> ['+1-111', '+1-222']
```

### Level 3: Groups, quantifiers, lookarounds and flags together

```python
from simplibs.regex import (
    DIGIT, LOOKBEHIND, NAMED_GROUP, ONE_OR_MORE, Flag, Literal, RegexPattern,
)

price = LOOKBEHIND(Literal("$")) + NAMED_GROUP(ONE_OR_MORE(DIGIT), "amount")
pattern = RegexPattern(price, flags={Flag.MULTILINE})
pattern.search("Total: $42").group("amount")   # -> '42'
```

### Level 4: Catch what the library refuses

```python
from simplibs.regex import DIGIT, Repeat, SimplibsRegexError

try:
    Repeat(DIGIT, min=3, max=1)
except SimplibsRegexError as error:
    print(error.error_name)   # REGEX_REPEAT_MAX_LESS_THAN_MIN_ERROR
```

---

## 🛠️ Architecture & Package Structure

```
src/simplibs/regex/
├── base_class/            ◄── Abstract base class Regex & precedence-aware rendering
│   ├── Regex.py
│   └── enums/Precedence.py
├── compiler/              ◄── RegexPattern — the compiled, ready-to-use runtime wrapper
├── containers/            ◄── Nodes that combine other nodes (Sequence, Alternation,
│                              Repeat, Group, Lookaround, Conditional)
├── elements/              ◄── Leaves of the tree (Literal, RawPattern, Anchor, AnyCharacter,
│                              CharacterType, CharacterRange, CharacterClass, GroupReference, CharacterCode)
├── exceptions/            ◄── SimplibsRegexError, the marker of every error
├── flags/                 ◄── The Flag enum (inline & compile-time regex flags)
├── presets/               ◄── Ready-made instances & factory functions over containers/elements 
│                              (anchors, character_types, character_classes, literals, quantifiers, 
│                              groups, lookaround, any_character)
└── testing/               ◄── Test helper for pattern terms (assert_pattern) — imported explicitly
```

The root exports the classes, the presets and `SimplibsRegexError`. The test helper is imported from its folder:

```python
from simplibs.regex import Literal, DIGIT, RegexPattern      # everything you build with
from simplibs.regex import SimplibsRegexError                # to catch the library's errors
from simplibs.regex.testing import assert_pattern            # tests only
```

---

## 🧩 The `Regex` Class

Every node in this library inherits from `Regex`. It defines the mandatory contract
(`to_pattern`), precedence-aware rendering, fixed-length introspection, and `+`/`|`
composition out of the box.

```python
class Regex(ABC):

    @abstractmethod
    def to_pattern(self) -> str:
        """Return this node's own regex fragment."""
        raise NotImplementedError

    def fixed_length(self) -> int | None:
        """Return this node's match width if fixed, else None."""
        return None

    def render(self, parent_precedence: "Precedence") -> str:
        """Render for embedding, wrapping in (?:...) exactly when needed."""
        ...

    def __add__(self, other: "Regex") -> "Regex": ...   # -> Sequence
    def __or__(self, other: "Regex") -> "Regex": ...    # -> Alternation
```

➡️ Full method-by-method reference: [README_REGEX_CLASS](https://github.com/simplibs/simplibs-regex/blob/main/docs/README_REGEX_CLASS.md)

---

## 📖 Quick Reference

### `containers/` — Composing nodes

| Class         | Description / Parameters                                                           |
|---------------|------------------------------------------------------------------------------------|
| `Sequence`    | Concatenation (`*nodes`). Behind `+`.                                              |
| `Alternation` | Logical OR (`*nodes`). Behind `\|`.                                                |
| `Repeat`      | Unifies all 14 quantifier syntaxes (`inner, min, max, mode`).                      |
| `Group`       | Unifies all 6 group syntaxes (`inner, capturing, name, atomic, flags, flags_off`). |
| `Lookaround`  | Unifies all 4 lookaround syntaxes (`inner, direction, negate`).                    |
| `Conditional` | Group-existence branching (`id_or_name, yes, no`).                                 |

➡️ [README_REGEX_CONTAINERS](https://github.com/simplibs/simplibs-regex/blob/main/docs/README_REGEX_CONTAINERS.md)

### `elements/` — Leaves of the tree

| Class            | Description                                                      |
|------------------|------------------------------------------------------------------|
| `Literal`        | Literal text, auto-escaped.                                      |
| `RawPattern`     | Escape hatch for raw regex syntax with no dedicated node yet.    |
| `Anchor`         | Zero-width position assertions (`^ $ \A \Z \z\* \b \B`).         |
| `AnyCharacter`   | The `.` wildcard.                                                |
| `CharacterType`  | Built-in classes (`\d \D \w \W \s \S`).                          |
| `CharacterRange` | `a-z`-style ranges — only inside `CharacterClass`.               |
| `CharacterClass` | `[...]` / `[^...]`.                                              |
| `GroupReference` | Backreferences (`\1`, `(?P=name)`).                              |
| `CharacterCode`  | Character-code escapes (`\xFF \uFFFF \Uhhhhhhhh \N{name} \ooo`). |

*\* `\z` requires Python 3.14+; see [README_REGEX_ELEMENTS](https://github.com/simplibs/simplibs-regex/blob/main/docs/README_REGEX_ELEMENTS.md#anchor).*

➡️ [README_REGEX_ELEMENTS](https://github.com/simplibs/simplibs-regex/blob/main/docs/README_REGEX_ELEMENTS.md)

### `flags/` — Inline & compile-time flags

`Flag` — `ASCII`, `IGNORECASE`, `MULTILINE`, `DOTALL`, `UNICODE`, `VERBOSE` — with the
restrictions of Python's `re` (only `imsx` can be turned off in a scoped group) checked
when the group is built.

➡️ [README_REGEX_FLAGS](https://github.com/simplibs/simplibs-regex/blob/main/docs/README_REGEX_FLAGS.md)

### `compiler/` — Compiled runtime wrapper

`RegexPattern` — compiles a tree once, then exposes `search`/`match`/`fullmatch`/
`findall`/`finditer`/`sub`/`subn`/`split`, thin delegation to the underlying
`re.Pattern`.

➡️ [README_REGEX_COMPILER](https://github.com/simplibs/simplibs-regex/blob/main/docs/README_REGEX_COMPILER.md)

### `presets/` — Ready-made instances & factories

* **`anchors`**: `START`, `END`, `START_STRING`, `END_STRING`, `WORD_BOUNDARY`, `NON_WORD_BOUNDARY`
* **`any_character`**: `ANY`
* **`character_types`**: `DIGIT`, `NON_DIGIT`, `WORD_CHARACTER`, `NON_WORD_CHARACTER`, `WHITESPACE`, `NON_WHITESPACE`
* **`character_classes`**: `LOWERCASE_LETTER`, `UPPERCASE_LETTER`, `LETTER`, `ALPHANUMERIC`, `HEX_DIGIT`
* **`literals`**: `TAB`, `NEWLINE`, `CARRIAGE_RETURN`, `FORM_FEED`, `VERTICAL_TAB`, `BELL`, `BACKSLASH`
* **`quantifiers`**: `OPTIONAL`, `ZERO_OR_MORE`, `ONE_OR_MORE`, `EXACTLY`, `AT_LEAST`, `BETWEEN`
* **`groups`**: `NAMED_GROUP`, `NON_CAPTURING`, `ATOMIC_GROUP`, `WITH_FLAGS`, `CASE_INSENSITIVE`, `VERBOSE_GROUP`
* **`lookaround`**: `LOOKAHEAD`, `NEGATIVE_LOOKAHEAD`, `LOOKBEHIND`, `NEGATIVE_LOOKBEHIND`

➡️ [README_REGEX_PRESETS](https://github.com/simplibs/simplibs-regex/blob/main/docs/README_REGEX_PRESETS.md)

---

### `testing/` — Test helper for pattern terms

`assert_pattern` — one call verifies the exact pattern string a term renders, the texts
it must match and the texts it must not. Built for testing presets and for libraries
built on top of this one (such as `simplibs-patterns`). Not imported by `simplibs.regex`
itself; import it explicitly. For terms that depend on their surroundings (lookarounds),
`finds=` checks what a search inside a longer text returns.

```python
from simplibs.regex.presets.character_types import DIGIT
from simplibs.regex.testing import assert_pattern

def test_digit(subtests):
    assert_pattern(subtests, DIGIT, "\\d", matches=["5"], non_matches=["a", "55"])
```

➡️ [README_REGEX_TESTING](https://github.com/simplibs/simplibs-regex/blob/main/docs/README_REGEX_TESTING.md)

---

## ⚠️ Exceptions

The library raises structured [`simplibs.exception`](https://pypi.org/project/simplibs-exception/) cards. Every one is
also a `SimplibsRegexError` and the built-in exception it wraps, and every error name starts with `REGEX_`.

| Error name | Class | Also a |
|---|---|---|
| `REGEX_NODE_IMMUTABLE_ERROR` | `ParamError` | `AttributeError` |
| `REGEX_COMPILER_INVALID_PATTERN_ERROR` | `ValidationError` | `re.error` (or the caught error) |
| `REGEX_CONTAINER_NO_NODES_ERROR` | `ParamError` | `ValueError` |
| `REGEX_NODE_NOT_REGEX_ERROR` | `ParamError` | `TypeError` |
| `REGEX_PARAM_NOT_IDENTIFIER_ERROR` | `ParamError` | `ValueError` |
| `REGEX_CONDITIONAL_INVALID_ID_TYPE_ERROR` | `ParamError` | `TypeError` |
| `REGEX_CONDITIONAL_INVALID_NUMERIC_ID_ERROR` | `ParamError` | `ValueError` |
| `REGEX_GROUP_FLAGS_OFF_RESTRICTED_ERROR` | `ParamError` | `ValueError` |
| `REGEX_GROUP_ASCII_UNICODE_CONFLICT_ERROR` | `ParamError` | `ValueError` |
| `REGEX_GROUP_ATOMIC_AND_FLAGS_CONFLICT_ERROR` | `ParamError` | `ValueError` |
| `REGEX_GROUP_ATOMIC_AND_NAME_CONFLICT_ERROR` | `ParamError` | `ValueError` |
| `REGEX_GROUP_FLAGS_OVERLAP_ERROR` | `ParamError` | `ValueError` |
| `REGEX_GROUP_FLAGS_REQUIRE_NON_CAPTURING_ERROR` | `ParamError` | `ValueError` |
| `REGEX_GROUP_NAME_AND_FLAGS_CONFLICT_ERROR` | `ParamError` | `ValueError` |
| `REGEX_GROUP_NAME_REQUIRES_CAPTURING_ERROR` | `ParamError` | `ValueError` |
| `REGEX_LOOKAROUND_VARIABLE_LENGTH_LOOKBEHIND_ERROR` | `ParamError` | `ValueError` |
| `REGEX_REPEAT_INNER_NOT_REPEATABLE_ERROR` | `ParamError` | `ValueError` |
| `REGEX_REPEAT_MAX_LESS_THAN_MIN_ERROR` | `ParamError` | `ValueError` |
| `REGEX_REPEAT_MIN_NEGATIVE_ERROR` | `ParamError` | `ValueError` |
| `REGEX_ANCHOR_REQUIRES_PYTHON_314_ERROR` | `ParamError` | `ValueError` |
| `REGEX_CHARACTER_CLASS_EMPTY_ERROR` | `ParamError` | `ValueError` |
| `REGEX_CHARACTER_CLASS_ITEM_NOT_ALLOWED_ERROR` | `ParamError` | `TypeError` |
| `REGEX_CHARACTER_CLASS_MULTI_CHARACTER_LITERAL_ERROR` | `ParamError` | `ValueError` |
| `REGEX_CHARACTER_CODE_INVALID_KIND_ERROR` | `ParamError` | `TypeError` |
| `REGEX_CHARACTER_CODE_INVALID_NAMED_VALUE_ERROR` | `ParamError` | `ValueError` |
| `REGEX_CHARACTER_CODE_INVALID_TYPE_ERROR` | `ParamError` | `TypeError` |
| `REGEX_CHARACTER_CODE_OUT_OF_RANGE_ERROR` | `ParamError` | `ValueError` |
| `REGEX_CHARACTER_CODE_UNKNOWN_NAME_ERROR` | `ParamError` | `ValueError` |
| `REGEX_CHARACTER_RANGE_INVALID_BOUNDARY_ERROR` | `ParamError` | `ValueError` |
| `REGEX_CHARACTER_RANGE_NO_STANDALONE_PATTERN_ERROR` | `ParamError` | `ValueError` |
| `REGEX_CHARACTER_RANGE_START_AFTER_END_ERROR` | `ParamError` | `ValueError` |
| `REGEX_GROUP_REFERENCE_INVALID_IDENTIFIER_ERROR` | `ParamError` | `ValueError` |
| `REGEX_GROUP_REFERENCE_INVALID_TYPE_ERROR` | `ParamError` | `TypeError` |
| `REGEX_GROUP_REFERENCE_NUMERIC_OUT_OF_RANGE_ERROR` | `ParamError` | `ValueError` |
| `REGEX_LITERAL_EMPTY_ERROR` | `ParamError` | `ValueError` |
| `REGEX_LITERAL_NOT_SINGLE_CHAR_ERROR` | `ParamError` | `ValueError` |
| `REGEX_RAW_PATTERN_EMPTY_ERROR` | `ParamError` | `ValueError` |
| `REGEX_PARAM_INVALID_TYPE_ERROR` | `ParamError` | `TypeError` |

➡️ [README_REGEX_EXCEPTIONS](https://github.com/simplibs/simplibs-regex/blob/main/docs/README_REGEX_EXCEPTIONS.md)

---

## 🔗 Related libraries

* **[`simplibs-exception`](https://pypi.org/project/simplibs-exception/)** — builds the error cards raised here.
* **[`simplibs-rules`](https://pypi.org/project/simplibs-rules/)** — the sister design: the same shape for validation rules.

---

## ☯️ About simplibs

All libraries in the **simplibs** (Simple Libraries) ecosystem share a common
engineering philosophy:

* **Dyslexia-friendly:**
We actively minimize cognitive load. Code is atomized into small, self-contained units,
files are named directly after the logical task they perform, and explanations describe
*why* something is designed, not just *what* it is.
* **Programmer's Zen:**
Nothing should be missing, and nothing should be superfluous. We value clean execution
paths and robust, understandable code architectures over rushed, messy feature sets.
* **Defensive Style:**
We actively anticipate edge cases and failure modes so that only safe operational paths
remain. Our code is built to degrade gracefully rather than crash unexpectedly.
* **Minimalism:**
Find the most direct path to the goal in as few operational steps as possible without
taking shortcuts on safety, readability, or completeness.
* **Code as Craft:**
Code should be pleasant to look at, readable at a glance, and evoke structural harmony.
We treat software engineering as a precision trade.

---

### 🤝 Contributing & Community

This is an **open-source project** built with love and care. We strongly believe in
community collaboration and welcome any feedback, bug reports, or feature ideas!

* **Want to contribute?** Feel free to open an Issue or submit a Pull Request.
* **Want to get in touch?** If you'd like to discuss the project further, collaborate,
  or just say hello, feel free to open a GitHub Issue or start a Discussion.

---

### 📝 License

This library is released under the **MIT License**. Build great things!

---
