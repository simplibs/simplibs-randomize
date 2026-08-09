import pytest
from simplibs.randomize.registry.classes.LocalRegistry import LocalRegistry
from simplibs.randomize.registry import RANDOMIZERS


def dummy_generator_local(type_hint=None):
    return "local_val"


def dummy_generator_global(type_hint=None):
    return "global_val"


def test_local_mapping_methods_clear():
    """Verifies clear() clears only local storage, leaving global overrides and defaults untouched."""
    registry = LocalRegistry()

    class LocalType:
        pass

    class GlobalType:
        pass

    registry[LocalType] = dummy_generator_local
    RANDOMIZERS[GlobalType] = dummy_generator_global

    try:
        assert len(registry._local_user_randomizers) == 1

        registry.clear()

        # Local should be cleared
        assert len(registry._local_user_randomizers) == 0
        assert len(registry._local_subclass_index) == 0

        # Global and defaults must stay intact
        assert GlobalType in RANDOMIZERS._user_randomizers
        assert len(registry._default_randomizers) > 0
    finally:
        if GlobalType in RANDOMIZERS._user_randomizers:
            del RANDOMIZERS._user_randomizers[GlobalType]


def test_local_mapping_methods_pop_success():
    """Verifies pop() successfully removes a local override without touching global state."""
    registry = LocalRegistry()

    class LocalType:
        pass

    registry[LocalType] = dummy_generator_local
    assert LocalType in registry

    popped = registry.pop(LocalType)
    assert popped is dummy_generator_local
    assert LocalType not in registry
    assert LocalType not in registry._local_user_randomizers


def test_local_mapping_methods_pop_fallback_and_errors():
    """Verifies pop() handles default values correctly and raises KeyError for missing local keys."""
    registry = LocalRegistry()

    class GlobalType:
        pass

    RANDOMIZERS[GlobalType] = dummy_generator_global
    try:
        # Popping a key that only exists globally should fail/raise KeyError 
        # (because pop targets local overrides through __getitem__ & delitem restrictions)
        with pytest.raises(KeyError):
            registry.pop(GlobalType)

        # Missing key with fallback default
        fallback = registry.pop("Missing", default="safe_default")
        assert fallback == "safe_default"

        # Missing key without default raises KeyError
        with pytest.raises(KeyError):
            registry.pop("Missing")
    finally:
        if GlobalType in RANDOMIZERS._user_randomizers:
            del RANDOMIZERS._user_randomizers[GlobalType]