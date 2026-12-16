import pytest
from simplibs.randomize.registry.classes.LocalRegistry import LocalRegistry
from simplibs.randomize.registry import RANDOMIZERS


def dummy_generator_local(type_hint=None):
    return "local_value"


def dummy_generator_global(type_hint=None):
    return "global_value"


def test_local_mapping_dunders_setitem() -> None:
    registry = LocalRegistry()

    class CustomType:
        pass

    registry[CustomType] = dummy_generator_local

    assert registry[CustomType] is dummy_generator_local
    assert CustomType in registry._local_user_randomizers
    assert CustomType in registry._local_subclass_index
    # Ensure it didn't leak into global singleton
    assert CustomType not in RANDOMIZERS._user_randomizers


def test_local_mapping_dunders_setitem_validations() -> None:
    registry = LocalRegistry()

    with pytest.raises((ValueError, TypeError)):
        registry[None] = dummy_generator_local

    with pytest.raises((ValueError, TypeError)):
        registry[str] = "not_callable"


def test_local_mapping_dunders_getitem_cascade_precedence() -> None:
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


def test_local_mapping_dunders_getitem_missing() -> None:
    registry = LocalRegistry()

    class CompletelyMissing:
        pass

    with pytest.raises(KeyError):
        _ = registry[CompletelyMissing]


def test_local_mapping_dunders_contains() -> None:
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


def test_local_mapping_dunders_delitem() -> None:
    registry = LocalRegistry()

    class LocalType:
        pass

    registry[LocalType] = dummy_generator_local
    assert LocalType in registry

    del registry[LocalType]
    assert LocalType not in registry
    assert LocalType not in registry._local_user_randomizers
    assert LocalType not in registry._local_subclass_index


def test_local_mapping_dunders_delitem_restrictions() -> None:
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


def test_local_mapping_dunders_iter_and_len() -> None:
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


def test_a_key_that_is_not_a_class_is_stored_locally_but_not_indexed_as_a_subclass_base() -> None:
    registry = LocalRegistry()

    registry["some-key"] = dummy_generator_local

    assert registry["some-key"] is dummy_generator_local
    assert "some-key" not in registry._local_subclass_index


def test_deleting_an_unknown_key_is_refused_with_the_key_not_found_error() -> None:
    registry = LocalRegistry()

    class Unknown:
        pass

    with pytest.raises(KeyError):
        del registry[Unknown]


def test_the_iteration_lists_a_key_overridden_in_more_tiers_only_once() -> None:
    registry = LocalRegistry()

    class OnlyHere:
        pass

    RANDOMIZERS[OnlyHere] = dummy_generator_global
    registry[OnlyHere] = dummy_generator_local
    registry[int] = dummy_generator_local
    RANDOMIZERS[int] = dummy_generator_global

    keys = list(registry)

    assert keys.count(OnlyHere) == 1
    assert keys.count(int) == 1
