from enum import Enum
from typing import Any, Tuple

import pytest
from simplibs.randomize.exceptions import RandomizeError
from simplibs.randomize.randomizers.type_aware.collections import randomize_tuple
from simplibs.randomize.registry import RANDOMIZERS, LocalRegistry


class Color(Enum):
    RED = 1
    GREEN = 2
    BLUE = 3


class NoRandomizer:
    pass


def test_a_bare_tuple_gives_a_tuple_of_strings() -> None:
    for _ in range(20):
        result = randomize_tuple(tuple, min_length=1, max_length=2)

        assert type(result) is tuple
        assert 1 <= len(result) <= 2
        assert all(type(item) is str for item in result)


def test_the_bare_typing_tuple_is_treated_like_the_bare_tuple() -> None:
    result = randomize_tuple(Tuple)

    assert type(result) is tuple
    assert 1 <= len(result) <= 5
    assert all(type(item) is str for item in result)


def test_the_default_length_of_a_variable_tuple_is_one_to_five() -> None:
    lengths = {len(randomize_tuple(tuple[int, ...])) for _ in range(300)}

    assert lengths == {1, 2, 3, 4, 5}


def test_a_variable_tuple_keeps_its_length_in_the_range_and_reaches_both_ends() -> None:
    lengths = {len(randomize_tuple(tuple[int, ...], min_length=2, max_length=4)) for _ in range(200)}

    assert lengths == {2, 3, 4}


def test_only_the_missing_bound_of_a_variable_tuple_gets_its_default() -> None:
    lengths_min = {len(randomize_tuple(tuple[int, ...], min_length=4)) for _ in range(100)}
    lengths_max = {len(randomize_tuple(tuple[int, ...], max_length=2)) for _ in range(100)}

    assert lengths_min == {4, 5}
    assert lengths_max == {1, 2}


def test_zero_length_bounds_give_an_empty_tuple() -> None:
    assert randomize_tuple(tuple[int, ...], min_length=0, max_length=0) == ()


def test_a_custom_randomizer_is_used_for_the_items() -> None:
    RANDOMIZERS[NoRandomizer] = lambda *_: "tuple_item"

    assert randomize_tuple(tuple[NoRandomizer, ...], min_length=2, max_length=2) == ("tuple_item", "tuple_item")


def test_a_fixed_shape_gives_one_item_of_each_type_in_order() -> None:
    result = randomize_tuple(tuple[int, str, bool, Color])

    assert len(result) == 4
    assert [type(item) for item in result] == [int, str, bool, Color]


def test_a_fixed_shape_of_one_type_has_one_item() -> None:
    result = randomize_tuple(tuple[int])

    assert len(result) == 1
    assert type(result[0]) is int


def test_the_empty_fixed_shape_gives_the_empty_tuple() -> None:
    assert randomize_tuple(tuple[()]) == ()


def test_the_items_of_a_fixed_shape_may_be_nested_types() -> None:
    result = randomize_tuple(tuple[list[int], dict[str, int], int | None])

    assert type(result[0]) is list and all(type(item) is int for item in result[0])
    assert type(result[1]) is dict
    assert result[2] is None or type(result[2]) is int


def test_the_items_of_a_variable_tuple_may_be_nested_types() -> None:
    result = randomize_tuple(tuple[list[int], ...], min_length=3, max_length=3)

    assert len(result) == 3
    assert all(type(item) is list and all(type(x) is int for x in item) for item in result)


def test_a_local_registry_reaches_the_items_of_a_fixed_shape() -> None:
    with LocalRegistry() as registry:
        registry[Color] = lambda *_: Color.RED

        assert randomize_tuple(tuple[Color, int])[0] is Color.RED


@pytest.mark.parametrize(
    "tuple_type",
    [tuple[NoRandomizer, ...], tuple[int, NoRandomizer]],
    ids=["variable", "fixed"],
)
def test_an_item_type_without_a_randomizer_is_refused(tuple_type: Any) -> None:
    with pytest.raises(RandomizeError) as caught:
        randomize_tuple(tuple_type)

    assert caught.value.error_name == "RANDOMIZE_RESOLVE_NOT_FOUND_ERROR"


@pytest.mark.parametrize(
    "kwargs",
    [{"min_length": 1}, {"max_length": 3}, {"min_length": 0, "max_length": 0}],
    ids=["min", "max", "both"],
)
@pytest.mark.parametrize("tuple_type", [tuple[int, str], tuple[()]], ids=["fixed", "empty"])
def test_lengths_are_refused_for_a_fixed_shape(tuple_type: Any, kwargs: dict[str, int]) -> None:
    with pytest.raises(RandomizeError) as caught:
        randomize_tuple(tuple_type, **kwargs)

    assert caught.value.error_name == "RANDOMIZE_TUPLE_LENGTH_NOT_ALLOWED_ERROR"


REFUSED = [
    ({"tuple_type": list[int]}, "RANDOMIZE_TYPE_ORIGIN_ERROR"),
    ({"tuple_type": int}, "RANDOMIZE_TYPE_ORIGIN_ERROR"),
    ({"min_length": 1.0}, "RANDOMIZE_PARAM_TYPE_ERROR"),
    ({"max_length": "5"}, "RANDOMIZE_PARAM_TYPE_ERROR"),
    ({"min_length": True}, "RANDOMIZE_PARAM_TYPE_ERROR"),
    ({"min_length": -1}, "RANDOMIZE_PARAM_BOUNDS_ERROR"),
    ({"max_length": -1}, "RANDOMIZE_PARAM_BOUNDS_ERROR"),
    ({"min_length": 5, "max_length": 2}, "RANDOMIZE_PARAM_RANGE_ERROR"),
]
REFUSED_IDS = ["origin-list", "origin-int", "min-type", "max-type", "min-bool", "min-negative", "max-negative", "range"]


@pytest.mark.parametrize(("kwargs", "error_name"), REFUSED, ids=REFUSED_IDS)
def test_a_bad_argument_is_refused_with_the_right_error_name(kwargs: dict[str, Any], error_name: str) -> None:
    kwargs = {"tuple_type": tuple[int, ...], **kwargs}

    with pytest.raises(RandomizeError) as caught:
        randomize_tuple(**kwargs)

    assert caught.value.error_name == error_name
