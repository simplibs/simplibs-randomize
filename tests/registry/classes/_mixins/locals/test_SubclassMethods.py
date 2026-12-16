import pytest
from simplibs.randomize.registry.classes.LocalRegistry import LocalRegistry
from simplibs.randomize.registry import RANDOMIZERS


def dummy_generator_local(type_hint=None):
    return "local_subclass"


def dummy_generator_global(type_hint=None):
    return "global_subclass"


def test_local_subclass_methods_empty_state() -> None:
    registry = LocalRegistry()
    # Might have default subclass mappings if any, but let's check basic response
    assert isinstance(registry.has_subclasses(), bool)


def test_local_subclass_methods_cascading_lookup() -> None:
    registry = LocalRegistry()

    class GlobalBase:
        pass

    class GlobalSub(GlobalBase):
        pass

    class LocalBase:
        pass

    class LocalSub(LocalBase):
        pass

    # Setup global subclass mapping
    RANDOMIZERS[GlobalBase] = dummy_generator_global

    try:
        # Setup local subclass mapping
        registry[LocalBase] = dummy_generator_local

        assert registry.has_subclasses() is True

        # Local inheritance lookup
        assert registry.subclass_search(LocalSub) is dummy_generator_local

        # Global inheritance fallback lookup from local registry
        assert registry.subclass_search(GlobalSub) is dummy_generator_global

    finally:
        if GlobalBase in RANDOMIZERS._user_randomizers:
            del RANDOMIZERS._user_randomizers[GlobalBase]


def test_local_subclass_methods_local_precedence_over_global() -> None:
    registry = LocalRegistry()

    class SharedBase:
        pass

    class SharedSub(SharedBase):
        pass

    # Register base in global
    RANDOMIZERS[SharedBase] = dummy_generator_global

    try:
        # Register same base in local with different generator
        registry[SharedBase] = dummy_generator_local

        # Local should take precedence over global
        assert registry.subclass_search(SharedSub) is dummy_generator_local

    finally:
        if SharedBase in RANDOMIZERS._user_randomizers:
            del RANDOMIZERS._user_randomizers[SharedBase]


def test_local_subclass_methods_type_guarding() -> None:
    registry = LocalRegistry()
    assert registry.subclass_search("not_a_type") is None
    assert registry.subclass_search(None) is None
    assert registry.subclass_search(123) is None


def test_a_local_virtual_subclass_is_found_through_issubclass() -> None:
    from abc import ABC

    class Base(ABC):
        pass

    class Virtual:
        pass

    Base.register(Virtual)
    registry = LocalRegistry()
    registry[Base] = dummy_generator_local

    assert registry.subclass_search(Virtual) is dummy_generator_local


def test_a_global_virtual_subclass_is_found_through_issubclass() -> None:
    from abc import ABC

    class Base(ABC):
        pass

    class Virtual:
        pass

    Base.register(Virtual)
    RANDOMIZERS[Base] = dummy_generator_global
    registry = LocalRegistry()

    assert registry.subclass_search(Virtual) is dummy_generator_global


def test_a_local_virtual_subclass_beats_a_global_one() -> None:
    from abc import ABC

    class LocalBase(ABC):
        pass

    class GlobalBase(ABC):
        pass

    class Virtual:
        pass

    LocalBase.register(Virtual)
    GlobalBase.register(Virtual)
    RANDOMIZERS[GlobalBase] = dummy_generator_global
    registry = LocalRegistry()
    registry[LocalBase] = dummy_generator_local

    assert registry.subclass_search(Virtual) is dummy_generator_local


def test_a_value_that_is_not_a_class_has_no_base_class() -> None:
    assert LocalRegistry().subclass_search(5) is None

def test_unrelated_global_classes_are_skipped_on_the_way_to_a_global_virtual_subclass() -> None:
    from abc import ABC

    class Unrelated:
        pass

    class Base(ABC):
        pass

    class Virtual:
        pass

    Base.register(Virtual)
    RANDOMIZERS[Unrelated] = dummy_generator_local
    RANDOMIZERS[Base] = dummy_generator_global
    registry = LocalRegistry()

    assert registry.subclass_search(Virtual) is dummy_generator_global
