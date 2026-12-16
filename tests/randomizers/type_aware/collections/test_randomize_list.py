from enum import Enum
from typing import Any, List, Literal

import pytest
from simplibs.randomize.exceptions import RandomizeError
from simplibs.randomize.randomizers.type_aware.collections import randomize_list
from simplibs.randomize.registry import RANDOMIZERS, LocalRegistry


class Color(Enum):
    RED = 1
    GREEN = 2
    BLUE = 3


class NoRandomizer:
    pass


def test_a_bare_list_gives_a_list_of_strings() -> None:
    for _ in range(20):
        result = randomize_list(list, min_length=1, max_length=2)

        assert type(result) is list
        assert 1 <= len(result) <= 2
        assert all(type(item) is str for item in result)


@pytest.mark.parametrize("item_type", [int, str, float, bool, Color], ids=["int", "str", "float", "bool", "enum"])
def test_the_items_have_the_type_of_the_argument(item_type: Any) -> None:
    result = randomize_list(list[item_type], min_length=3, max_length=3)

    assert len(result) == 3
    assert all(type(item) is item_type for item in result)


def test_the_length_stays_in_the_range_and_both_ends_are_reached() -> None:
    lengths = {len(randomize_list(list[int], min_length=2, max_length=4)) for _ in range(200)}

    assert lengths == {2, 3, 4}


def test_zero_length_bounds_give_an_empty_list() -> None:
    assert randomize_list(list[int], min_length=0, max_length=0) == []


def test_a_custom_randomizer_is_used_for_the_items() -> None:
    RANDOMIZERS[NoRandomizer] = lambda *_: 42

    assert randomize_list(list[NoRandomizer], min_length=3, max_length=3) == [42, 42, 42]


NESTED = [
    (list[list[int]], lambda item: type(item) is list and all(type(x) is int for x in item)),
    (list[dict[str, int]], lambda item: type(item) is dict and all(type(k) is str and type(v) is int for k, v in item.items())),
    (list[int | None], lambda item: item is None or type(item) is int),
    (list[Literal["a", "b"]], lambda item: item in ("a", "b")),
    (list[tuple[int, str]], lambda item: type(item) is tuple and type(item[0]) is int and type(item[1]) is str),
    (list[Color], lambda item: type(item) is Color),
]
NESTED_IDS = ["list", "dict", "optional", "literal", "tuple", "enum"]


@pytest.mark.parametrize(("list_type", "check"), NESTED, ids=NESTED_IDS)
def test_the_items_of_a_nested_type_keep_their_arguments(list_type: Any, check: Any) -> None:
    result = randomize_list(list_type, min_length=5, max_length=5)

    assert len(result) == 5
    assert all(check(item) for item in result)


def test_a_local_registry_reaches_the_items() -> None:
    with LocalRegistry() as registry:
        registry[Color] = lambda *_: Color.BLUE

        assert randomize_list(list[Color], min_length=2, max_length=2) == [Color.BLUE, Color.BLUE]


def test_an_item_type_without_a_randomizer_is_refused_before_anything_is_generated() -> None:
    with pytest.raises(RandomizeError) as caught:
        randomize_list(list[NoRandomizer])

    assert caught.value.error_name == "RANDOMIZE_RESOLVE_NOT_FOUND_ERROR"


REFUSED = [
    ({"list_type": dict[str, int]}, "RANDOMIZE_TYPE_ORIGIN_ERROR"),
    ({"list_type": list[int, str]}, "RANDOMIZE_TYPE_ARGS_ERROR"),
    ({"min_length": 1.0}, "RANDOMIZE_PARAM_TYPE_ERROR"),
    ({"max_length": "5"}, "RANDOMIZE_PARAM_TYPE_ERROR"),
    ({"min_length": -1}, "RANDOMIZE_PARAM_BOUNDS_ERROR"),
    ({"max_length": -1}, "RANDOMIZE_PARAM_BOUNDS_ERROR"),
    ({"min_length": 4, "max_length": 1}, "RANDOMIZE_PARAM_RANGE_ERROR"),
]
REFUSED_IDS = ["origin", "args-len", "min-type", "max-type", "min-negative", "max-negative", "range"]


@pytest.mark.parametrize(("kwargs", "error_name"), REFUSED, ids=REFUSED_IDS)
def test_a_bad_argument_is_refused_with_the_right_error_name(kwargs: dict[str, Any], error_name: str) -> None:
    kwargs = {"list_type": list[int], **kwargs}

    with pytest.raises(RandomizeError) as caught:
        randomize_list(**kwargs)

    assert caught.value.error_name == error_name


def test_the_bare_typing_list_is_treated_like_the_bare_list() -> None:
    result = randomize_list(List, min_length=2, max_length=2)

    assert type(result) is list
    assert len(result) == 2
    assert all(type(item) is str for item in result)


def test_a_parametrized_typing_list_works() -> None:
    result = randomize_list(List[int], min_length=2, max_length=2)

    assert len(result) == 2
    assert all(type(item) is int for item in result)
