from abc import ABC
from typing import Annotated, Any, Literal, Optional, Union

import pytest
from simplibs.randomize import get_randomizer
from simplibs.randomize.randomizers.type_aware.collections import randomize_dict, randomize_list, randomize_set, randomize_tuple
from simplibs.randomize.randomizers.stand_alone.primitives import randomize_int
from simplibs.randomize.randomizers.type_aware.structural import randomize_literal, randomize_union
from simplibs.randomize.registry import RANDOMIZERS, LocalRegistry


class Animal:
    pass


class Dog(Animal):
    pass


class Puppy(Dog):
    pass


class Unregistered:
    pass


def make_generator(label: str) -> Any:
    def generator(*_: Any, **__: Any) -> str:
        return label

    generator.__name__ = f"generator_{label}"
    return generator


def test_none_gives_none() -> None:
    assert get_randomizer(None) is None


def test_the_default_call_gives_none() -> None:
    assert get_randomizer() is None


def test_an_exact_key_is_found() -> None:
    generator = make_generator("animal")
    RANDOMIZERS[Animal] = generator

    assert get_randomizer(Animal) is generator


def test_a_type_that_is_nowhere_gives_none() -> None:
    assert get_randomizer(Unregistered) is None


@pytest.mark.parametrize(
    ("value_type", "expected"),
    [
        (list[int], randomize_list),
        (dict[str, int], randomize_dict),
        (set[int], randomize_set),
        (tuple[int, ...], randomize_tuple),
        (tuple[()], randomize_tuple),
        (int | str, randomize_union),
        (Union[int, str], randomize_union),
        (Optional[int], randomize_union),
        (Literal["a", "b"], randomize_literal),
    ],
    ids=["list", "dict", "set", "tuple", "empty-tuple", "pipe-union", "typing-union", "optional", "literal"],
)
def test_a_generic_type_is_found_by_its_origin(value_type: Any, expected: Any) -> None:
    assert get_randomizer(value_type) is expected


@pytest.mark.parametrize(
    ("value", "expected"),
    [(5, randomize_int), ([1], randomize_list), ({}, randomize_dict), ({1}, randomize_set), ((1,), randomize_tuple)],
    ids=["int", "list", "dict", "set", "tuple"],
)
def test_an_instance_is_found_by_its_type(value: Any, expected: Any) -> None:
    assert get_randomizer(value) is expected


@pytest.mark.parametrize("unhashable", [[int], {}, {int}, [[1]]], ids=["list-of-type", "empty-dict", "set", "nested-list"])
def test_an_unhashable_input_does_not_break_the_exact_key_step(unhashable: Any) -> None:
    assert get_randomizer(unhashable) is not None


def test_an_unhashable_input_of_an_unknown_kind_gives_none() -> None:
    class UnhashableThing:
        __hash__ = None  # type: ignore[assignment]

    assert get_randomizer(UnhashableThing()) is None


@pytest.mark.parametrize(
    "value_type",
    [Annotated[int, "meta"], Annotated[Annotated[int, "a"], "b"]],
    ids=["simple", "nested"],
)
def test_annotated_is_looked_up_as_the_wrapped_type(value_type: Any) -> None:
    assert get_randomizer(value_type) is randomize_int


def test_annotated_with_a_generic_is_looked_up_by_the_origin_of_the_wrapped_type() -> None:
    assert get_randomizer(Annotated[list[int], "meta"]) is randomize_list


def test_annotated_with_a_user_type_finds_the_user_randomizer() -> None:
    generator = make_generator("animal")
    RANDOMIZERS[Animal] = generator

    assert get_randomizer(Annotated[Animal, "meta"]) is generator


def test_a_subclass_uses_the_randomizer_of_its_base() -> None:
    generator = make_generator("animal")
    RANDOMIZERS[Animal] = generator

    assert get_randomizer(Dog) is generator
    assert get_randomizer(Puppy) is generator


@pytest.mark.parametrize("order", ["base-first", "subclass-first"])
def test_the_nearest_base_wins_whatever_the_order_of_registration(order: str) -> None:
    animal, dog = make_generator("animal"), make_generator("dog")

    if order == "base-first":
        RANDOMIZERS[Animal] = animal
        RANDOMIZERS[Dog] = dog
    else:
        RANDOMIZERS[Dog] = dog
        RANDOMIZERS[Animal] = animal

    assert get_randomizer(Puppy) is dog
    assert get_randomizer(Dog) is dog
    assert get_randomizer(Animal) is animal


def test_a_virtual_subclass_is_found_through_issubclass() -> None:
    class Base(ABC):
        pass

    class Virtual:
        pass

    Base.register(Virtual)
    generator = make_generator("base")
    RANDOMIZERS[Base] = generator

    assert get_randomizer(Virtual) is generator


def test_a_local_registry_is_visible_only_inside_its_context() -> None:
    generator = make_generator("local")

    with LocalRegistry() as registry:
        registry[Unregistered] = generator

        assert get_randomizer(Unregistered) is generator

    assert get_randomizer(Unregistered) is None


def test_a_local_randomizer_overrides_a_global_one_of_the_same_class() -> None:
    global_generator, local_generator = make_generator("global"), make_generator("local")
    RANDOMIZERS[Dog] = global_generator

    with LocalRegistry() as registry:
        registry[Dog] = local_generator

        assert get_randomizer(Dog) is local_generator
        assert get_randomizer(Puppy) is local_generator

    assert get_randomizer(Dog) is global_generator


def test_a_local_base_does_not_beat_a_nearer_global_class() -> None:
    global_dog, local_animal = make_generator("global_dog"), make_generator("local_animal")
    RANDOMIZERS[Dog] = global_dog

    with LocalRegistry() as registry:
        registry[Animal] = local_animal

        assert get_randomizer(Puppy) is global_dog
        assert get_randomizer(Dog) is global_dog
        assert get_randomizer(Animal) is local_animal


def test_a_local_registry_does_not_change_the_global_one() -> None:
    with LocalRegistry() as registry:
        registry[Animal] = make_generator("local")

    assert Animal not in RANDOMIZERS
