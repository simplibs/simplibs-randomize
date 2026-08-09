import pytest
from simplibs.randomize.registry.classes.LocalRegistry import LocalRegistry
from simplibs.randomize.registry import RANDOMIZERS


def dummy_generator_local(type_hint=None):
    return "local_registry_dummy"


def dummy_generator_global(type_hint=None):
    return "global_registry_dummy"


def test_local_registry_initialization_and_repr():
    """Verifies LocalRegistry initializes empty local dicts, links global state, and formats __repr__ correctly."""
    registry = LocalRegistry()

    assert isinstance(registry._local_user_randomizers, dict)
    assert isinstance(registry._local_subclass_index, dict)
    assert len(registry._local_user_randomizers) == 0
    assert len(registry._local_subclass_index) == 0
    assert len(registry._default_randomizers) > 0

    # Verify __repr__ structure
    repr_str = repr(registry)
    assert "LocalRegistry" in repr_str
    assert "local_overrides=0" in repr_str
    assert "local_subclasses=0" in repr_str
    assert "global_overrides=" in repr_str
    assert "global_subclasses=" in repr_str
    assert f"defaults_count={len(registry._default_randomizers)}" in repr_str


def test_local_registry_isolation_and_cascade_precedence():
    """Verifies 3-tier resolution precedence (local -> global -> defaults) and local write isolation."""
    registry = LocalRegistry()

    class LocalOnlyType: pass
    class SharedType: pass

    # 1. Setup global override to test cascade fallback
    RANDOMIZERS[SharedType] = dummy_generator_global
    try:
        # Before local override, SharedType should resolve via global tier
        assert registry[SharedType] is dummy_generator_global
        assert registry.has_global_user_override(SharedType) is True
        assert registry.has_local_user_override(SharedType) is False

        # 2. Setup local override for SharedType (should take precedence over global)
        registry[SharedType] = dummy_generator_local
        assert registry[SharedType] is dummy_generator_local
        assert registry.has_local_user_override(SharedType) is True

        # Ensure global singleton value was NOT changed/polluted by local assignment
        assert RANDOMIZERS[SharedType] is dummy_generator_global

        # 3. Test local-only assignment (does not appear in global at all)
        registry[LocalOnlyType] = dummy_generator_local
        assert registry[LocalOnlyType] is dummy_generator_local
        assert LocalOnlyType not in RANDOMIZERS._user_randomizers

        # 4. Test default fallback tier (int is in defaults)
        assert int in registry
        assert registry[int] is not None

        # 5. Test deletion removes only local override
        del registry[SharedType]
        # Now it should fall back to global again
        assert registry[SharedType] is dummy_generator_global

    finally:
        # Clean up global state
        if SharedType in RANDOMIZERS._user_randomizers:
            del RANDOMIZERS._user_randomizers[SharedType]
        if LocalOnlyType in RANDOMIZERS._user_randomizers:
            del RANDOMIZERS._user_randomizers[LocalOnlyType]


def test_local_registry_subclass_cascade_search():
    """Verifies cascading subclass search across local and global subclass indices."""
    registry = LocalRegistry()

    class GlobalBase:
        pass

    class GlobalSub(GlobalBase):
        pass

    class LocalBase:
        pass

    class LocalSub(LocalBase):
        pass

    RANDOMIZERS[GlobalBase] = dummy_generator_global
    try:
        registry[LocalBase] = dummy_generator_local

        assert registry.has_subclasses() is True

        # Search local subclass
        assert registry.subclass_search(LocalSub) is dummy_generator_local

        # Search global subclass via cascade fallback
        assert registry.subclass_search(GlobalSub) is dummy_generator_global

    finally:
        if GlobalBase in RANDOMIZERS._user_randomizers:
            del RANDOMIZERS._user_randomizers[GlobalBase]


def test_local_registry_contextual_api_and_reset():
    """Verifies context manager protocol, context-bound execution, and local clear/reset methods."""
    registry = LocalRegistry()

    class CustomType: pass

    registry[CustomType] = dummy_generator_local

    # 1. Test context manager and instance contextual api method execution
    with registry as active_reg:
        assert active_reg is registry
        assert registry.get_randomizer(CustomType) is dummy_generator_local
        assert registry.randomize(CustomType) == "local_registry_dummy"

    # 2. Test overview inspection
    overview = registry.get_keys_overview()
    assert CustomType in overview["local_user_overrides"]
    assert int in overview["defaults"]

    # 3. Test local reset (should clear local overrides without touching globals)
    registry.reset()
    assert len(registry._local_user_randomizers) == 0
    assert len(registry._local_subclass_index) == 0
    assert CustomType not in registry