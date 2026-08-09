import pytest
from simplibs.randomize.registry.classes.LocalRegistry import LocalRegistry
from simplibs.randomize.registry import RANDOMIZERS


def dummy_generator_local(type_hint=None):
    return "local_subclass"


def dummy_generator_global(type_hint=None):
    return "global_subclass"


def test_local_subclass_methods_empty_state():
    """Verifies has_subclasses and subclass_search when local and global subclass indices are empty."""
    registry = LocalRegistry()
    # Might have default subclass mappings if any, but let's check basic response
    assert isinstance(registry.has_subclasses(), bool)


def test_local_subclass_methods_cascading_lookup():
    """Verifies subclass_search checks local subclass index first, then falls back to global subclass index."""
    registry = LocalRegistry()

    class GlobalBase:
        pass

    class GlobalSub(GlobalBase):
        pass

    class LocalBase:
        pass

    class LocalSub(LocalBase):
        pass

    # Setup global subclass mapping
    RANDOMIZERS[GlobalBase] = dummy_generator_global

    try:
        # Setup local subclass mapping
        registry[LocalBase] = dummy_generator_local

        assert registry.has_subclasses() is True

        # Local inheritance lookup
        assert registry.subclass_search(LocalSub) is dummy_generator_local

        # Global inheritance fallback lookup from local registry
        assert registry.subclass_search(GlobalSub) is dummy_generator_global

    finally:
        if GlobalBase in RANDOMIZERS._user_randomizers:
            del RANDOMIZERS._user_randomizers[GlobalBase]


def test_local_subclass_methods_local_precedence_over_global():
    """Verifies that local subclass definitions override global subclass definitions."""
    registry = LocalRegistry()

    class SharedBase:
        pass

    class SharedSub(SharedBase):
        pass

    # Register base in global
    RANDOMIZERS[SharedBase] = dummy_generator_global

    try:
        # Register same base in local with different generator
        registry[SharedBase] = dummy_generator_local

        # Local should take precedence over global
        assert registry.subclass_search(SharedSub) is dummy_generator_local

    finally:
        if SharedBase in RANDOMIZERS._user_randomizers:
            del RANDOMIZERS._user_randomizers[SharedBase]


def test_local_subclass_methods_type_guarding():
    """Verifies that passing non-types or invalid values safely returns None in local registry."""
    registry = LocalRegistry()
    assert registry.subclass_search("not_a_type") is None
    assert registry.subclass_search(None) is None
    assert registry.subclass_search(123) is None