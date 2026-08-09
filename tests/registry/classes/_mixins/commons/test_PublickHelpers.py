import pytest
from simplibs.randomize.registry.classes.RandomizersRegistry import RandomizersRegistry


def dummy_generator(type_hint=None):
    return "public_helper_dummy"


def test_public_helpers_add_and_remove():
    """Verifies add() and remove() work as ergonomic wrappers for item assignment and popping."""
    registry = RandomizersRegistry()

    class CustomType:
        pass

    # Test add()
    registry.add(CustomType, dummy_generator)
    assert registry[CustomType] is dummy_generator
    assert registry.has_user_override(CustomType) is True

    # Test remove() returning the value and cleaning up
    removed_val = registry.remove(CustomType)
    assert removed_val is dummy_generator
    assert CustomType not in registry

    # Test remove() on non-existent key safely returns None instead of raising KeyError
    missing_res = registry.remove(CustomType)
    assert missing_res is None


def test_public_helpers_add_many_and_remove_many():
    """Verifies add_many() and remove_many() handle batch dictionary updates and batch deletions."""
    registry = RandomizersRegistry()

    class TypeA: pass
    class TypeB: pass
    class TypeC: pass

    batch_dict = {
        TypeA: dummy_generator,
        TypeB: dummy_generator,
    }

    # Test add_many()
    registry.add_many(batch_dict)
    assert registry[TypeA] is dummy_generator
    assert registry[TypeB] is dummy_generator

    # Test remove_many() with an iterable of keys (including a non-existent key to test safety)
    registry.remove_many([TypeA, TypeB, TypeC])

    assert TypeA not in registry
    assert TypeB not in registry
    assert TypeC not in registry


def test_public_helpers_reset():
    """Verifies reset() acts as an ergonomic alias for clear()."""
    registry = RandomizersRegistry()

    class CustomType:
        pass

    registry.add(CustomType, dummy_generator)
    assert len(registry._user_randomizers) == 1

    registry.reset()
    assert len(registry._user_randomizers) == 0