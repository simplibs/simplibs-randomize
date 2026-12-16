from enum import Enum
from typing import Any, Optional

import pytest
from simplibs.randomize.exceptions import RandomizeError
from simplibs.randomize.randomizers.meta_types import randomize_any
from simplibs.randomize.registry import RANDOMIZERS, LocalRegistry


class Color(Enum):
    RED = 1
    GREEN = 2


class NoRandomizer:
    pass


def test_without_arguments_a_string_is_returned() -> None:
    assert all(type(randomize_any()) is str for _ in range(20))


def test_every_given_type_can_be_chosen() -> None:
    results = [randomize_any(int, str, bool) for _ in range(200)]

    assert {type(result) for result in results} == {int, str, bool}


def test_a_single_type_is_always_used() -> None:
    assert all(type(randomize_any(float)) is float for _ in range(20))


def test_generic_types_keep_their_arguments() -> None:
    results = [randomize_any(list[list[int]], dict[str, bool]) for _ in range(60)]

    for result in results:
        if type(result) is list:
            assert all(type(item) is list and all(type(x) is int for x in item) for item in result)
        else:
            assert type(result) is dict and all(type(v) is bool for v in result.values())
    assert {type(result) for result in results} == {list, dict}


def test_an_enum_a_union_and_a_tuple_are_accepted() -> None:
    results = [randomize_any(Color, Optional[int], tuple[int, str]) for _ in range(300)]

    kinds = {type(result) for result in results}
    assert kinds >= {Color, int, tuple}


def test_an_instance_is_a_pattern_of_its_type() -> None:
    results = [randomize_any(5) for _ in range(30)]

    assert all(type(result) is int for result in results)
    assert len(set(results)) > 1


def test_a_custom_randomizer_is_used() -> None:
    RANDOMIZERS[NoRandomizer] = lambda *_: "custom"

    assert randomize_any(NoRandomizer) == "custom"


def test_a_local_registry_is_used() -> None:
    with LocalRegistry() as registry:
        registry[Color] = lambda *_: Color.GREEN

        assert randomize_any(Color) is Color.GREEN


def test_a_choice_without_a_randomizer_is_refused_even_when_it_would_not_be_drawn() -> None:
    with pytest.raises(RandomizeError) as caught:
        randomize_any(int, NoRandomizer)

    assert caught.value.error_name == "RANDOMIZE_RESOLVE_NOT_FOUND_ERROR"
