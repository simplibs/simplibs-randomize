import pytest
from simplibs.randomize.registry.classes.RandomizersRegistry import RandomizersRegistry


def dummy_generator(type_hint=None):
    return "dummy"


def test_mapping_dunders_setitem_and_getitem():
    """Verifies __setitem__ assigns to user overrides, handles subclass indexing, and __getitem__ resolves correctly."""
    registry = RandomizersRegistry()

    class CustomType:
        pass

    # 1. Test basic assignment and exact lookup
    registry[CustomType] = dummy_generator
    assert registry[CustomType] is dummy_generator
    assert CustomType in registry._user_randomizers

    # 2. Test that classes are automatically indexed into _subclass_index
    assert CustomType in registry._subclass_index
    assert registry._subclass_index[CustomType] is dummy_generator


def test_mapping_dunders_setitem_validations():
    """Verifies that __setitem__ triggers proper validation errors for None keys or non-callable values."""
    registry = RandomizersRegistry()

    # None key validation check
    with pytest.raises((ValueError, TypeError)):
        registry[None] = dummy_generator

    # Non-callable value validation check
    with pytest.raises((ValueError, TypeError)):
        registry[str] = "not_a_callable"


def test_mapping_dunders_getitem_fallback_and_missing():
    """Verifies __getitem__ falls back to system defaults and raises KeyError for completely missing keys."""
    registry = RandomizersRegistry()

    # Fallback to default (int is in ALL_DEFAULT)
    assert registry[int] is not None

    # Completely missing key should raise KeyError (via raise_key_not_found)
    class MissingType:
        pass

    with pytest.raises(KeyError):
        _ = registry[MissingType]


def test_mapping_dunders_contains():
    """Verifies __contains__ checks both user overrides and default randomizers."""
    registry = RandomizersRegistry()

    class CustomType:
        pass

    # Before adding
    assert CustomType not in registry

    # After adding user override
    registry[CustomType] = dummy_generator
    assert CustomType in registry

    # Default check
    assert int in registry


def test_mapping_dunders_delitem():
    """Verifies __delitem__ removes user overrides and cleans up subclass indices."""
    registry = RandomizersRegistry()

    class CustomType:
        pass

    registry[CustomType] = dummy_generator
    assert CustomType in registry
    assert CustomType in registry._user_randomizers
    assert CustomType in registry._subclass_index

    # Delete item
    del registry[CustomType]

    assert CustomType not in registry
    assert CustomType not in registry._user_randomizers
    assert CustomType not in registry._subclass_index


def test_mapping_dunders_delitem_edge_cases():
    """Verifies __delitem__ raises KeyError when deleting missing keys or trying to delete system defaults."""
    registry = RandomizersRegistry()

    class MissingType:
        pass

    # Deleting non-existent custom key raises KeyError
    with pytest.raises(KeyError):
        del registry[MissingType]

    # Deleting a built-in default key (like int) directly should be blocked/raise KeyError
    with pytest.raises(KeyError):
        del registry[int]


def test_mapping_dunders_iter_and_len():
    """Verifies __iter__ yields deduplicated keys with user precedence, and __len__ counts correctly."""
    registry = RandomizersRegistry()

    class CustomType:
        pass

    registry[CustomType] = dummy_generator

    # Test iteration
    keys = list(registry)
    assert CustomType in keys
    # User overrides should come first or be present
    assert keys[0] is CustomType

    # Test length (user overrides + defaults, deduplicated)
    total_len = len(registry)
    assert total_len >= len(registry._default_randomizers)