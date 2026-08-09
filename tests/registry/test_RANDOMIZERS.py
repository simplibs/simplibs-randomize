import pytest
from simplibs.randomize.registry.RANDOMIZERS import (
    RANDOMIZERS,
    add_randomizer,
    add_randomizers,
    remove_randomizer,
    remove_randomizers,
    reset_randomizers,
    subclass_search,
)
from simplibs.randomize.registry.classes.RandomizersRegistry import RandomizersRegistry


def dummy_generator(type_hint=None):
    return "singleton_dummy"


def test_randomizers_singleton_instance():
    """Verifies that RANDOMIZERS is a valid instance of RandomizersRegistry."""
    assert isinstance(RANDOMIZERS, RandomizersRegistry)


def test_exported_add_and_remove_functions():
    """Verifies module-level add_randomizer, add_randomizers, remove_randomizer, and remove_randomizers operate on the singleton."""
    class TypeA: pass
    class TypeB: pass
    class TypeC: pass

    try:
        # Test add_randomizer alias
        add_randomizer(TypeA, dummy_generator)
        assert RANDOMIZERS[TypeA] is dummy_generator

        # Test add_randomizers batch alias
        add_randomizers({TypeB: dummy_generator, TypeC: dummy_generator})
        assert RANDOMIZERS[TypeB] is dummy_generator
        assert RANDOMIZERS[TypeC] is dummy_generator

        # Test remove_randomizer alias
        removed = remove_randomizer(TypeA)
        assert removed is dummy_generator
        assert TypeA not in RANDOMIZERS

        # Test remove_many / remove_randomizers batch alias
        remove_randomizers([TypeB, TypeC])
        assert TypeB not in RANDOMIZERS
        assert TypeC not in RANDOMIZERS

    finally:
        # Clean up any leftover keys in singleton
        RANDOMIZERS.reset()


def test_exported_subclass_search_and_reset_functions():
    """Verifies subclass_search and reset_randomizers module-level functions work correctly."""
    class BaseClass: pass
    class SubClass(BaseClass): pass

    try:
        add_randomizer(BaseClass, dummy_generator)

        # Test subclass_search alias
        found = subclass_search(SubClass)
        assert found is dummy_generator

        # Test reset_randomizers alias clears the singleton
        reset_randomizers()
        assert len(RANDOMIZERS._user_randomizers) == 0
        assert len(RANDOMIZERS._subclass_index) == 0

    finally:
        RANDOMIZERS.reset()