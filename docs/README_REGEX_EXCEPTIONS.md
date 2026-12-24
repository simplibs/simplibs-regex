# ⚠️ `regex/exceptions` — The Library's Errors

Every error of the library is a structured [`simplibs.exception`](https://pypi.org/project/simplibs-exception/) card:
it names the parameter, what was expected, what arrived and how to fix it. Each one is also a `SimplibsRegexError`,
and also the built-in exception it wraps.

---

## 🧭 Table of Contents

* [`SimplibsRegexError`](#simplibsregexerror)
* [All error names](#all-error-names)

[⬅️ Back to main README](../README.md)

---

### `SimplibsRegexError`

A marker that says "this came from `simplibs-regex`". Catch it to handle everything the library raises.

**Type:** a subclass of `Exception` with no behavior of its own, mixed into every card.

**Example usage:**
```python
try:
    Repeat(DIGIT, min=-1)
except SimplibsRegexError as error:
    print(error.error_name)      # REGEX_REPEAT_MIN_NEGATIVE_ERROR
```

The same error can be caught as `ParamError`, `ValueError` or `SimplibsRegexError`.

**Not marked:** errors that `re` itself raises while a compiled pattern is being used (for example a wrong
group name in a replacement text).

[▲ Back to top](#-table-of-contents)

---

## All error names

### `base_class/`

| Error name | Class | Also a |
|---|---|---|
| `REGEX_NODE_IMMUTABLE_ERROR` | `ParamError` | `AttributeError` |

### `compiler/`

| Error name | Class | Also a |
|---|---|---|
| `REGEX_COMPILER_INVALID_PATTERN_ERROR` | `ValidationError` | `re.error` (or the caught error) |

### `containers/`

| Error name | Class | Also a |
|---|---|---|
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

### `elements/`

| Error name | Class | Also a |
|---|---|---|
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

### Shared checks

| Error name | Class | Also a |
|---|---|---|
| `REGEX_PARAM_INVALID_TYPE_ERROR` | `ParamError` | `TypeError` |

[▲ Back to top](#-table-of-contents)

---

[⬅️ Back to main README](../README.md)
