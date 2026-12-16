import pytest
from simplibs.randomize.exceptions import RandomizeError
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


def test_randomizers_singleton_instance() -> None:
    assert isinstance(RANDOMIZERS, RandomizersRegistry)


def test_exported_add_and_remove_functions() -> None:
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


def test_exported_subclass_search_and_reset_functions() -> None:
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


def test_the_default_randomizers_of_the_singleton_are_read_only() -> None:
    with pytest.raises(TypeError):
        RANDOMIZERS._default_randomizers[int] = lambda: 1  # type: ignore[index]


def test_pop_does_not_remove_a_default_and_without_a_default_value_it_raises() -> None:
    with pytest.raises(RandomizeError) as caught:
        RANDOMIZERS.pop(int)

    assert caught.value.error_name == "RANDOMIZE_REGISTRY_POP_NOT_FOUND_ERROR"
    assert RANDOMIZERS.get(int) is not None


def test_pop_of_a_default_key_with_a_default_value_returns_that_value() -> None:
    assert RANDOMIZERS.pop(int, "fallback") == "fallback"
    assert RANDOMIZERS.get(int) is not None


def test_pop_removes_a_user_override_and_the_default_comes_back() -> None:
    default = RANDOMIZERS[int]
    override = lambda *_: 1
    RANDOMIZERS[int] = override

    assert RANDOMIZERS.pop(int) is override
    assert RANDOMIZERS[int] is default
