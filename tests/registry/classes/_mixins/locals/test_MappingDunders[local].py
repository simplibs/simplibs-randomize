import pytest
from simplibs.randomize.registry.classes.LocalRegistry import LocalRegistry
from simplibs.randomize.registry import RANDOMIZERS


def dummy_generator_local(type_hint=None):
    return "local_value"


def dummy_generator_global(type_hint=None):
    return "global_value"


def test_local_mapping_dunders_setitem():
    """Verifies __setitem__ stores data strictly in local storage and indexes classes locally."""
    registry = LocalRegistry()

    class CustomType:
        pass

    registry[CustomType] = dummy_generator_local

    assert registry[CustomType] is dummy_generator_local
    assert CustomType in registry._local_user_randomizers
    assert CustomType in registry._local_subclass_index
    # Ensure it didn't leak into global singleton
    assert CustomType not in RANDOMIZERS._user_randomizers


def test_local_mapping_dunders_setitem_validations():
    """Verifies that __setitem__ validates None keys and non-callable values."""
    registry = LocalRegistry()

    with pytest.raises((ValueError, TypeError)):
        registry[None] = dummy_generator_local

    with pytest.raises((ValueError, TypeError)):
        registry[str] = "not_callable"


def test_local_mapping_dunders_getitem_cascade_precedence():
    """Verifies __getitem__ resolves via 3-tier precedence: local -> global -> defaults."""
    registry = LocalRegistry()

    class TierType:
        pass

    # 1. Default tier check (int is in defaults)
    assert registry[int] is not None

    # 2. Global override tier setup & check
    RANDOMIZERS[TierType] = dummy_generator_global
    try:
        assert registry[TierType] is dummy_generator_global

        # 3. Local override tier setup & check (should override global)
        registry[TierType] = dummy_generator_local
        assert registry[TierType] is dummy_generator_local
    finally:
        # Cleanup global state
        if TierType in RANDOMIZERS._user_randomizers:
            del RANDOMIZERS[TierType]


def test_local_mapping_dunders_getitem_missing():
    """Verifies __getitem__ raises KeyError when a key is completely missing across all tiers."""
    registry = LocalRegistry()

    class CompletelyMissing:
        pass

    with pytest.raises(KeyError):
        _ = registry[CompletelyMissing]


def test_local_mapping_dunders_contains():
    """Verifies __contains__ checks local overrides, global overrides, and defaults."""
    registry = LocalRegistry()

    class GlobalType:
        pass

    class LocalType:
        pass

    RANDOMIZERS[GlobalType] = dummy_generator_global
    try:
        registry[LocalType] = dummy_generator_local

        assert LocalType in registry
        assert GlobalType in registry
        assert int in registry  # default
        assert "NonExistent" not in registry
    finally:
        if GlobalType in RANDOMIZERS._user_randomizers:
            del RANDOMIZERS._user_randomizers[GlobalType]


def test_local_mapping_dunders_delitem():
    """Verifies __delitem__ removes local overrides and cleans up local subclass indices."""
    registry = LocalRegistry()

    class LocalType:
        pass

    registry[LocalType] = dummy_generator_local
    assert LocalType in registry

    del registry[LocalType]
    assert LocalType not in registry
    assert LocalType not in registry._local_user_randomizers
    assert LocalType not in registry._local_subclass_index


def test_local_mapping_dunders_delitem_restrictions():
    """Verifies __delitem__ raises KeyError and triggers safety validations when trying to delete global or default keys."""
    registry = LocalRegistry()

    class GlobalType:
        pass

    RANDOMIZERS[GlobalType] = dummy_generator_global
    try:
        # Trying to delete a key that only exists globally from a local registry should fail
        with pytest.raises(KeyError):
            del registry[GlobalType]

        # Trying to delete a built-in default should fail
        with pytest.raises(KeyError):
            del registry[int]
    finally:
        if GlobalType in RANDOMIZERS._user_randomizers:
            del RANDOMIZERS._user_randomizers[GlobalType]


def test_local_mapping_dunders_iter_and_len():
    """Verifies __iter__ yields deduplicated keys with local-first precedence, and __len__ counts layers correctly."""
    registry = LocalRegistry()

    class GlobalType:
        pass

    class LocalType:
        pass

    RANDOMIZERS[GlobalType] = dummy_generator_global
    try:
        registry[LocalType] = dummy_generator_local

        keys = list(registry)
        # Local should appear before global/defaults
        assert keys[0] is LocalType
        assert GlobalType in keys

        # Length should cover local + global + defaults deduplicated
        assert len(registry) >= len(RANDOMIZERS._default_randomizers)
    finally:
        if GlobalType in RANDOMIZERS._user_randomizers:
            del RANDOMIZERS._user_randomizers[GlobalType]