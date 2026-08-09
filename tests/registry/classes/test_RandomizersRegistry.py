import pytest
from simplibs.randomize.registry.classes.RandomizersRegistry import RandomizersRegistry


def dummy_generator(type_hint=None):
    return "global_registry_dummy"


def test_randomizers_registry_initialization_and_repr():
    """Verifies that RandomizersRegistry initializes with empty dicts, correct default counts, and valid __repr__."""
    registry = RandomizersRegistry()

    assert isinstance(registry._user_randomizers, dict)
    assert isinstance(registry._subclass_index, dict)
    assert len(registry._user_randomizers) == 0
    assert len(registry._subclass_index) == 0
    assert len(registry._default_randomizers) > 0

    # Verify __repr__ structure includes overrides, subclasses, and default counts
    repr_str = repr(registry)
    assert "RandomizersRegistry" in repr_str
    assert "own_overrides=0" in repr_str
    assert "subclasses=0" in repr_str
    assert f"defaults_count={len(registry._default_randomizers)}" in repr_str


def test_randomizers_registry_dunders_and_fallback():
    """Verifies direct dunder operations (assignment, retrieval, membership, deletion) and default fallbacks."""
    registry = RandomizersRegistry()

    # 1. Test fallback to system defaults (int is part of ALL_DEFAULT)
    assert int in registry
    assert registry[int] is not None

    # 2. Add custom randomizer via direct dunder assignment
    class CustomType:
        pass

    registry[CustomType] = dummy_generator

    assert CustomType in registry
    assert registry[CustomType] is dummy_generator
    assert len(registry._user_randomizers) == 1

    # 3. Test deletion via del dunder
    del registry[CustomType]
    assert CustomType not in registry
    assert len(registry._user_randomizers) == 0


def test_randomizers_registry_subclass_search():
    """Verifies registration and inheritance-based subclass searches on the registry."""
    registry = RandomizersRegistry()

    class BaseClass:
        pass

    class SubClass(BaseClass):
        pass

    # Register randomizer for base class (triggers subclass indexing)
    registry.add(BaseClass, dummy_generator)

    assert registry.has_subclasses() is True

    # Search for subclass should resolve to BaseClass randomizer
    found = registry.subclass_search(SubClass)
    assert found is dummy_generator


def test_randomizers_registry_integration_lifecycle_and_context():
    """Verifies the complete integration lifecycle: context management, context-bound execution, and reset."""
    registry = RandomizersRegistry()

    class CustomType:
        pass

    registry[CustomType] = dummy_generator

    # 1. Test context manager protocol and context-bound API execution
    with registry as active_reg:
        assert active_reg is registry

        # get_randomizer inside context
        assert registry.get_randomizer(CustomType) is dummy_generator

        # randomize execution inside context
        val = registry.randomize(CustomType)
        assert val == "global_registry_dummy"

    # 2. Test key overview structure
    overview = registry.get_keys_overview()
    assert CustomType in overview["user_overrides"]
    assert CustomType in overview["subclass_index"]
    assert int in overview["defaults"]

    # 3. Test reset lifecycle
    registry.reset()
    assert len(registry._user_randomizers) == 0
    assert len(registry._subclass_index) == 0
    assert registry.has_subclasses() is False
    assert "own_overrides=0" in repr(registry)