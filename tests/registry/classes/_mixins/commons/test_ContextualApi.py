import pytest
from simplibs.randomize.registry.classes.LocalRegistry import LocalRegistry


def dummy_generator(type_hint=None):
    return "contextual_dummy_value"


def test_contextual_api_get_randomizer():
    """Verifies that registry.get_randomizer() binds the context and resolves randomizers successfully."""
    registry = LocalRegistry()

    class CustomType:
        pass

    registry[CustomType] = dummy_generator

    # Call get_randomizer via the contextual API method on the instance
    resolved = registry.get_randomizer(CustomType)
    assert resolved is dummy_generator

    # Missing type handling
    class MissingType:
        pass

    assert registry.get_randomizer(MissingType) is None


def test_contextual_api_randomize():
    """Verifies that registry.randomize() binds context and executes randomization correctly."""
    registry = LocalRegistry()

    class CustomType:
        pass

    registry[CustomType] = dummy_generator

    # Generate value using context-bound method
    val = registry.randomize(CustomType)
    assert val == "contextual_dummy_value"

    # Built-in fallback type should also work within the context
    int_val = registry.randomize(int)
    assert isinstance(int_val, int)


def test_contextual_api_bulk_randomizer():
    """Verifies that registry.bulk_randomizer() operates correctly under the instance context."""
    registry = LocalRegistry()

    class CustomType:
        pass

    registry[CustomType] = dummy_generator

    # Test bulk generation with positional items
    results = registry.bulk_randomizer(CustomType, int)
    assert isinstance(results, tuple)
    assert len(results) == 2
    assert results[0] == "contextual_dummy_value"
    assert isinstance(results[1], int)

    # Test bulk retrieval of randomizer callables via get_randomizers=True
    generators = registry.bulk_randomizer(CustomType, get_randomizers=True)
    assert isinstance(generators, tuple)
    assert generators[0] is dummy_generator