import importlib
from pathlib import Path
from types import MappingProxyType

import pytest

PACKAGE_NAME = "randomize"  # the part after `simplibs.`, filled in by the generator

package = importlib.import_module(f"simplibs.{PACKAGE_NAME}")

EXPECTED: set[str] = {
    # Facade functions
    "randomize", "get_randomizer", "bulk_randomizer",
    # Tools
    "value_type_name",
    # Exception
    "RandomizeError",
    # Registry classes
    "RegistryBase", "RandomizersRegistry", "LocalRegistry",
    # The global registry and its functions
    "RANDOMIZERS", "add_randomizer", "add_randomizers", "remove_randomizer", "remove_randomizers", "reset_randomizers", "subclass_search",
    # Default randomizers, read-only mappings
    "ALL_DEFAULT", "ALL_STAND_ALONE", "ALL_TYPE_AWARE", "ALL_META_TYPES", "ALL_PRIMITIVES", "ALL_TEMPORAL", "ALL_SPECIAL", "ALL_COLLECTIONS", "ALL_STRUCTURAL",
    # Meta types
    "get_none", "randomize_any",
    # Primitives
    "randomize_bool", "randomize_bytes", "randomize_decimal", "randomize_float", "randomize_int", "randomize_str",
    # Special
    "randomize_path", "randomize_uuid",
    # Temporal
    "randomize_date", "randomize_datetime", "randomize_time", "randomize_timedelta",
    # Collections
    "randomize_dict", "randomize_list", "randomize_set", "randomize_tuple",
    # Structural
    "randomize_enum", "randomize_literal", "randomize_union",
}

# The sub-packages of the root: besides the public names the package shows only these.
SUBPACKAGES: set[str] = {"exceptions", "randomizers", "registry", "tools"}

CALLABLES: tuple[str, ...] = (
    "randomize", "get_randomizer", "bulk_randomizer", "value_type_name",
    "add_randomizer", "add_randomizers", "remove_randomizer", "remove_randomizers", "reset_randomizers", "subclass_search",
    "get_none", "randomize_any",
    "randomize_bool", "randomize_bytes", "randomize_decimal", "randomize_float", "randomize_int", "randomize_str",
    "randomize_path", "randomize_uuid",
    "randomize_date", "randomize_datetime", "randomize_time", "randomize_timedelta",
    "randomize_dict", "randomize_list", "randomize_set", "randomize_tuple",
    "randomize_enum", "randomize_literal", "randomize_union",
)
CLASSES: tuple[str, ...] = ("RandomizeError", "RegistryBase", "RandomizersRegistry", "LocalRegistry")

# No sub-package has an `__all__` of its own: it is only in the root.
DOMAINS: dict[str, set[str]] = {}

# The names of the root that are the very objects of a sub-package: the name and the sub-package it comes from.
ORIGINS: dict[str, str] = {
    "RandomizeError": "exceptions",
    "value_type_name": "tools.decorator",
    "RegistryBase": "registry.classes",
    "RandomizersRegistry": "registry.classes",
    "LocalRegistry": "registry.classes",
    "RANDOMIZERS": "registry",
    "add_randomizer": "registry",
    "add_randomizers": "registry",
    "remove_randomizer": "registry",
    "remove_randomizers": "registry",
    "reset_randomizers": "registry",
    "subclass_search": "registry",
    "ALL_DEFAULT": "randomizers",
    "ALL_STAND_ALONE": "randomizers",
    "ALL_TYPE_AWARE": "randomizers",
    "ALL_META_TYPES": "randomizers",
    "ALL_PRIMITIVES": "randomizers",
    "ALL_TEMPORAL": "randomizers",
    "ALL_SPECIAL": "randomizers",
    "ALL_COLLECTIONS": "randomizers",
    "ALL_STRUCTURAL": "randomizers",
    "get_none": "randomizers.meta_types",
    "randomize_any": "randomizers.meta_types",
    "randomize_bool": "randomizers.stand_alone.primitives",
    "randomize_bytes": "randomizers.stand_alone.primitives",
    "randomize_decimal": "randomizers.stand_alone.primitives",
    "randomize_float": "randomizers.stand_alone.primitives",
    "randomize_int": "randomizers.stand_alone.primitives",
    "randomize_str": "randomizers.stand_alone.primitives",
    "randomize_path": "randomizers.stand_alone.special",
    "randomize_uuid": "randomizers.stand_alone.special",
    "randomize_date": "randomizers.stand_alone.temporal",
    "randomize_datetime": "randomizers.stand_alone.temporal",
    "randomize_time": "randomizers.stand_alone.temporal",
    "randomize_timedelta": "randomizers.stand_alone.temporal",
    "randomize_dict": "randomizers.type_aware.collections",
    "randomize_list": "randomizers.type_aware.collections",
    "randomize_set": "randomizers.type_aware.collections",
    "randomize_tuple": "randomizers.type_aware.collections",
    "randomize_enum": "randomizers.type_aware.structural",
    "randomize_literal": "randomizers.type_aware.structural",
    "randomize_union": "randomizers.type_aware.structural",
}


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


MAPPINGS = ("ALL_DEFAULT", "ALL_STAND_ALONE", "ALL_TYPE_AWARE", "ALL_META_TYPES", "ALL_PRIMITIVES", "ALL_TEMPORAL", "ALL_SPECIAL", "ALL_COLLECTIONS", "ALL_STRUCTURAL")


@pytest.mark.parametrize("name", MAPPINGS)
def test_the_default_mappings_are_read_only(name: str) -> None:
    mapping = getattr(package, name)

    assert isinstance(mapping, MappingProxyType)
    with pytest.raises(TypeError):
        mapping[int] = lambda: 1


def test_the_global_registry_is_an_instance_of_the_registry_class() -> None:
    assert isinstance(package.RANDOMIZERS, package.RandomizersRegistry)


@pytest.mark.parametrize("name", ["unwrap_annotated", "validate_item_type_has_randomizer", "raise_randomizer_not_found", "CURRENT_REGISTRY", "get_current_registry"])
def test_the_inner_helpers_are_not_in_the_root(name: str) -> None:
    assert not hasattr(package, name)
