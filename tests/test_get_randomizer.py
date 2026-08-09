import pytest
from typing import Literal, Union
from simplibs.randomize.get_randomizer import get_randomizer
from simplibs.randomize.registry import RANDOMIZERS
from simplibs.randomize.registry.classes.LocalRegistry import LocalRegistry


def dummy_generator_int(type_hint=None):
    return 42


def dummy_generator_list(type_hint=None):
    return [1, 2, 3]


def dummy_generator_base(type_hint=None):
    return "base_resolved"


def test_get_randomizer_none_guard():
    """Verifies get_randomizer returns None immediately when input is None."""
    assert get_randomizer(None) is None


def test_get_randomizer_exact_lookup():
    """Verifies step 3: exact key matching in the active registry."""

    class CustomType:
        pass

    try:
        RANDOMIZERS[CustomType] = dummy_generator_int
        assert get_randomizer(CustomType) is dummy_generator_int
    finally:
        if CustomType in RANDOMIZERS._user_randomizers:
            del RANDOMIZERS._user_randomizers[CustomType]


def test_get_randomizer_generic_origin():
    """Verifies step 4: generic origin resolution (e.g. list[int] resolves via list)."""
    # list origin is typically registered by default in system defaults
    generator = get_randomizer(list[int])
    assert generator is not None


def test_get_randomizer_subclass_lookup():
    """Verifies step 6: inheritance-based subclass resolution."""

    class Animal:
        pass

    class Dog(Animal):
        pass

    try:
        RANDOMIZERS[Animal] = dummy_generator_base

        # Dog should resolve to Animal's randomizer via subclass search
        assert get_randomizer(Dog) is dummy_generator_base
    finally:
        if Animal in RANDOMIZERS._user_randomizers:
            del RANDOMIZERS._user_randomizers[Animal]


def test_get_randomizer_local_context_support():
    """Verifies that get_randomizer respects active local registry context scopes."""

    class LocalScopedType: pass

    local_reg = LocalRegistry()
    local_reg[LocalScopedType] = dummy_generator_list

    # Outside context, should not be found
    assert get_randomizer(LocalScopedType) is None

    # Inside local registry context, should be found successfully
    with local_reg:
        assert get_randomizer(LocalScopedType) is dummy_generator_list


def test_get_randomizer_unresolvable_returns_none():
    """Verifies that unresolvable types safely return None without throwing exceptions."""

    class UnregisteredType: pass

    assert get_randomizer(UnregisteredType) is None