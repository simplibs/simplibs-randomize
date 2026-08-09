import pytest
from simplibs.randomize.registry.classes.RandomizersRegistry import RandomizersRegistry


def dummy_generator(type_hint=None):
    return "subclass_dummy"


def test_global_subclass_methods_empty_state():
    """Verifies has_subclasses and subclass_search behave correctly when no subclasses are registered."""
    registry = RandomizersRegistry()
    assert registry.has_subclasses() is False
    assert registry.subclass_search(int) is None


def test_global_subclass_methods_inheritance_lookup():
    """Verifies subclass_search successfully finds randomizers registered for base classes."""
    registry = RandomizersRegistry()

    class Animal: pass

    class Dog(Animal): pass

    class Cat(Animal): pass

    class Unrelated: pass

    # Register randomizer for base class (setting via registry triggers subclass indexing)
    registry[Animal] = dummy_generator

    assert registry.has_subclasses() is True

    # Subclasses should resolve to Animal's randomizer
    assert registry.subclass_search(Dog) is dummy_generator
    assert registry.subclass_search(Cat) is dummy_generator

    # Unrelated class should return None
    assert registry.subclass_search(Unrelated) is None


def test_global_subclass_methods_type_guarding():
    """Verifies that passing non-types or invalid values safely returns None without raising TypeError."""
    registry = RandomizersRegistry()

    class BaseClass: pass

    registry[BaseClass] = dummy_generator

    # Passing an instance instead of a class type
    assert registry.subclass_search(BaseClass()) is None
    # Passing primitives or strings
    assert registry.subclass_search("not_a_type") is None
    assert registry.subclass_search(123) is None
    assert registry.subclass_search(None) is None