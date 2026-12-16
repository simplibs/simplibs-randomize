import pytest
from simplibs.randomize.registry.classes.RandomizersRegistry import RandomizersRegistry


def dummy_generator(type_hint=None):
    return "dummy"


def test_mapping_dunders_setitem_and_getitem() -> None:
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


def test_mapping_dunders_setitem_validations() -> None:
    registry = RandomizersRegistry()

    # None key validation check
    with pytest.raises((ValueError, TypeError)):
        registry[None] = dummy_generator

    # Non-callable value validation check
    with pytest.raises((ValueError, TypeError)):
        registry[str] = "not_a_callable"


def test_mapping_dunders_getitem_fallback_and_missing() -> None:
    registry = RandomizersRegistry()

    # Fallback to default (int is in ALL_DEFAULT)
    assert registry[int] is not None

    # Completely missing key should raise KeyError (via raise_key_not_found)
    class MissingType:
        pass

    with pytest.raises(KeyError):
        _ = registry[MissingType]


def test_mapping_dunders_contains() -> None:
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


def test_mapping_dunders_delitem() -> None:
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


def test_mapping_dunders_delitem_edge_cases() -> None:
    registry = RandomizersRegistry()

    class MissingType:
        pass

    # Deleting non-existent custom key raises KeyError
    with pytest.raises(KeyError):
        del registry[MissingType]

    # Deleting a built-in default key (like int) directly should be blocked/raise KeyError
    with pytest.raises(KeyError):
        del registry[int]


def test_mapping_dunders_iter_and_len() -> None:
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


def test_a_key_that_is_not_a_class_is_stored_but_not_indexed_as_a_subclass_base() -> None:
    registry = RandomizersRegistry()

    registry["some-key"] = dummy_generator

    assert registry["some-key"] is dummy_generator
    assert "some-key" not in registry._subclass_index


def test_the_iteration_lists_an_overridden_default_key_only_once() -> None:
    registry = RandomizersRegistry()
    registry[int] = dummy_generator

    keys = list(registry)

    assert keys.count(int) == 1
    assert keys[0] is int


def test_getting_an_unknown_key_is_refused() -> None:
    registry = RandomizersRegistry()

    class Unknown:
        pass

    with pytest.raises(KeyError):
        registry[Unknown]
