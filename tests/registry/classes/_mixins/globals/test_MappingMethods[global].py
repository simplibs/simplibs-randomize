import pytest
from simplibs.randomize.registry.classes.RandomizersRegistry import RandomizersRegistry
from simplibs.sentinels import UNSET


def dummy_generator(type_hint=None):
    return "dummy"


def test_global_mapping_methods_clear():
    """Verifies clear() wipes out user overrides and subclass indices while keeping defaults intact."""
    registry = RandomizersRegistry()

    class CustomType:
        pass

    registry[CustomType] = dummy_generator
    assert len(registry._user_randomizers) == 1
    assert len(registry._subclass_index) == 1

    registry.clear()

    assert len(registry._user_randomizers) == 0
    assert len(registry._subclass_index) == 0
    # Defaults must remain untouched
    assert len(registry._default_randomizers) > 0


def test_global_mapping_methods_pop_success():
    """Verifies pop() successfully removes an existing key and returns its value."""
    registry = RandomizersRegistry()

    class CustomType:
        pass

    registry[CustomType] = dummy_generator
    assert CustomType in registry

    popped = registry.pop(CustomType)
    assert popped is dummy_generator
    assert CustomType not in registry
    assert CustomType not in registry._user_randomizers


def test_global_mapping_methods_pop_with_default_sentinel():
    """Verifies pop() returns default value or raises KeyError when key is missing."""
    registry = RandomizersRegistry()

    # Missing key with explicit default fallback
    fallback_val = registry.pop("NonExistent", default="custom_default")
    assert fallback_val == "custom_default"

    # Missing key with explicit None default (distinguished from UNSET via sentinel)
    none_val = registry.pop("NonExistent", default=None)
    assert none_val is None

    # Missing key without default argument raises KeyError (via raise_pop_key_not_found)
    with pytest.raises(KeyError):
        registry.pop("NonExistent")