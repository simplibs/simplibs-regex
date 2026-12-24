import importlib
from pathlib import Path

import pytest

PACKAGE_NAME = "regex"  # the part after `simplibs.`, filled in by the generator

package = importlib.import_module(f"simplibs.{PACKAGE_NAME}")

# The public names, written out by hand. Adding or removing one is a decision.
EXPECTED: set[str] = {
    "SimplibsRegexError",
    "Regex",
    "RegexPattern",
    "Anchor",
    "AnchorKind",
    "AnyCharacter",
    "CharacterClass",
    "CharacterRange",
    "CharacterType",
    "CharacterTypeKind",
    "CharacterCode",
    "CharacterCodeKind",
    "GroupReference",
    "Literal",
    "RawPattern",
    "Alternation",
    "Conditional",
    "Group",
    "Lookaround",
    "LookaroundDirection",
    "Repeat",
    "RepeatMode",
    "Sequence",
    "Flag",
    "END",
    "END_STRING",
    "NON_WORD_BOUNDARY",
    "START",
    "START_STRING",
    "WORD_BOUNDARY",
    "ANY",
    "DIGIT",
    "NON_DIGIT",
    "NON_WHITESPACE",
    "NON_WORD_CHARACTER",
    "WHITESPACE",
    "WORD_CHARACTER",
    "ALPHANUMERIC",
    "HEX_DIGIT",
    "LETTER",
    "LOWERCASE_LETTER",
    "UPPERCASE_LETTER",
    "ATOMIC_GROUP",
    "CASE_INSENSITIVE",
    "NAMED_GROUP",
    "NON_CAPTURING",
    "VERBOSE_GROUP",
    "WITH_FLAGS",
    "LOOKAHEAD",
    "LOOKBEHIND",
    "NEGATIVE_LOOKAHEAD",
    "NEGATIVE_LOOKBEHIND",
    "BACKSLASH",
    "BELL",
    "CARRIAGE_RETURN",
    "FORM_FEED",
    "NEWLINE",
    "TAB",
    "VERTICAL_TAB",
    "AT_LEAST",
    "BETWEEN",
    "EXACTLY",
    "ONE_OR_MORE",
    "OPTIONAL",
    "ZERO_OR_MORE",
}

# Besides the public names the package shows only its sub-packages.
SUBPACKAGES: set[str] = {"base_class", "compiler", "containers", "elements", "exceptions", "flags", "presets", "testing"}

# Fill in to check that the names are of the right kind (callable, class).
CALLABLES: tuple[str, ...] = (
    "ATOMIC_GROUP", "CASE_INSENSITIVE", "NAMED_GROUP", "NON_CAPTURING", "VERBOSE_GROUP", "WITH_FLAGS",
    "LOOKAHEAD", "LOOKBEHIND", "NEGATIVE_LOOKAHEAD", "NEGATIVE_LOOKBEHIND",
    "AT_LEAST", "BETWEEN", "EXACTLY", "ONE_OR_MORE", "OPTIONAL", "ZERO_OR_MORE",
)
CLASSES: tuple[str, ...] = (
    "SimplibsRegexError", "Regex", "RegexPattern",
    "Anchor", "AnchorKind", "AnyCharacter", "CharacterClass", "CharacterRange",
    "CharacterType", "CharacterTypeKind", "CharacterCode", "CharacterCodeKind",
    "GroupReference", "Literal", "RawPattern",
    "Alternation", "Conditional", "Group", "Lookaround", "LookaroundDirection",
    "Repeat", "RepeatMode", "Sequence", "Flag",
)

# Sub-packages with an `__all__` of their own.
DOMAINS: dict[str, set[str]] = {"exceptions": {"SimplibsRegexError"}, "testing": {"assert_pattern"}}

# Names of the root that are the very objects of a sub-package.
ORIGINS: dict[str, str] = {}


def test_the_public_names_are_exactly_the_agreed_ones() -> None:
    assert set(package.__all__) == EXPECTED


def test_no_name_is_listed_twice() -> None:
    assert len(package.__all__) == len(set(package.__all__))


@pytest.mark.parametrize("name", sorted(EXPECTED))
def test_every_public_name_exists(name: str) -> None:
    assert hasattr(package, name)


def test_a_star_import_brings_exactly_the_public_names() -> None:
    namespace: dict = {}
    exec(f"from simplibs.{PACKAGE_NAME} import *", namespace)
    namespace.pop("__builtins__")
    assert set(namespace) == EXPECTED


def test_nothing_else_is_public() -> None:
    # Besides the public names, the package shows only its own sub-packages.
    public = {name for name in dir(package) if not name.startswith("_")}
    assert public - set(package.__all__) <= SUBPACKAGES


@pytest.mark.parametrize("name", CALLABLES)
def test_the_functions_are_callable(name: str) -> None:
    assert callable(getattr(package, name))


@pytest.mark.parametrize("name", CLASSES)
def test_the_classes_are_classes(name: str) -> None:
    assert isinstance(getattr(package, name), type)


@pytest.mark.parametrize("domain", sorted(DOMAINS))
def test_a_sub_package_lists_exactly_its_agreed_names(domain: str) -> None:
    module = importlib.import_module(f"simplibs.{PACKAGE_NAME}.{domain}")
    assert set(module.__all__) == DOMAINS[domain]
    assert len(module.__all__) == len(set(module.__all__))
    assert all(hasattr(module, name) for name in module.__all__)


@pytest.mark.parametrize(("name", "origin"), sorted(ORIGINS.items()))
def test_a_root_name_is_the_very_object_of_its_sub_package(name: str, origin: str) -> None:
    module = importlib.import_module(f"simplibs.{PACKAGE_NAME}.{origin}")
    assert getattr(package, name) is getattr(module, name), name


def test_the_package_is_marked_as_typed() -> None:
    assert (Path(package.__file__).parent / "py.typed").is_file()


# Add here, only where the library has them:
#   - the documented values of the root's constants
#   - names that must NOT be in the root (kept in a sub-package), asserted absent
#   - `__main__.py` exists, if the package can be run as a module
