from enum import Enum
from typing import Any, Set

import pytest
from simplibs.randomize.exceptions import RandomizeError
from simplibs.randomize.randomizers.type_aware.collections import randomize_set
from simplibs.randomize.registry import RANDOMIZERS, LocalRegistry


class Color(Enum):
    RED = 1
    GREEN = 2
    BLUE = 3


class NoRandomizer:
    pass


def test_a_bare_set_gives_a_set_of_strings() -> None:
    for _ in range(20):
        result = randomize_set(set, min_length=1, max_length=2)

        assert type(result) is set
        assert 1 <= len(result) <= 2
        assert all(type(item) is str for item in result)


@pytest.mark.parametrize("item_type", [int, str, float, bool, Color], ids=["int", "str", "float", "bool", "enum"])
def test_the_items_have_the_type_of_the_argument(item_type: Any) -> None:
    result = randomize_set(set[item_type], min_length=2, max_length=2)

    assert len(result) == 2
    assert all(type(item) is item_type for item in result)


def test_the_length_stays_in_the_range_and_both_ends_are_reached() -> None:
    lengths = {len(randomize_set(set[int], min_length=2, max_length=4)) for _ in range(200)}

    assert lengths == {2, 3, 4}


def test_zero_length_bounds_give_an_empty_set() -> None:
    assert randomize_set(set[int], min_length=0, max_length=0) == set()


def test_a_custom_randomizer_is_used_for_the_items() -> None:
    counter = iter(range(100, 200))
    RANDOMIZERS[NoRandomizer] = lambda *_: next(counter)

    assert randomize_set(set[NoRandomizer], min_length=3, max_length=3) == {100, 101, 102}


def test_a_set_of_hundreds_of_unique_integers_is_possible() -> None:
    result = randomize_set(set[int], min_length=500, max_length=500)

    assert len(result) == 500
    assert all(type(item) is int for item in result)


def test_the_items_of_a_nested_type_are_generated_by_randomize() -> None:
    result = randomize_set(set[tuple[int, str]], min_length=3, max_length=3)

    assert len(result) == 3
    assert all(type(item) is tuple and type(item[0]) is int and type(item[1]) is str for item in result)


def test_a_local_registry_reaches_the_items() -> None:
    with LocalRegistry() as registry:
        registry[Color] = lambda *_: Color.BLUE

        assert randomize_set(set[Color], min_length=1, max_length=1) == {Color.BLUE}


def test_a_set_with_too_few_distinct_values_is_refused_and_does_not_return_a_shorter_one() -> None:
    with pytest.raises(RandomizeError) as caught:
        randomize_set(set[bool], min_length=3, max_length=3)

    assert caught.value.error_name == "RANDOMIZE_COLLECTION_MIN_LENGTH_ERROR"
    assert isinstance(caught.value, ValueError)


def test_a_constant_randomizer_gives_one_item_when_one_is_enough() -> None:
    RANDOMIZERS[NoRandomizer] = lambda *_: "same"

    assert randomize_set(set[NoRandomizer], min_length=1, max_length=3, max_attempts=5) == {"same"}


def test_a_constant_randomizer_is_refused_when_more_items_are_required() -> None:
    RANDOMIZERS[NoRandomizer] = lambda *_: "same"

    with pytest.raises(RandomizeError) as caught:
        randomize_set(set[NoRandomizer], min_length=2, max_length=3, max_attempts=5)

    assert caught.value.error_name == "RANDOMIZE_COLLECTION_MIN_LENGTH_ERROR"


@pytest.mark.parametrize(
    ("max_attempts", "expected_draws"),
    [(0, 2), (3, 5)],
    ids=["no-tolerance", "three-duplicates"],
)
def test_max_attempts_counts_consecutive_duplicates(max_attempts: int, expected_draws: int) -> None:
    draws: list[str] = []

    def constant(*_: Any) -> str:
        draws.append("same")
        return "same"

    RANDOMIZERS[NoRandomizer] = constant

    with pytest.raises(RandomizeError):
        randomize_set(set[NoRandomizer], min_length=3, max_length=3, max_attempts=max_attempts)

    assert len(draws) == expected_draws


def test_the_duplicate_counter_restarts_after_every_new_item() -> None:
    sequence = iter(["a", "a", "b", "b", "c", "c"])
    RANDOMIZERS[NoRandomizer] = lambda *_: next(sequence)

    result = randomize_set(set[NoRandomizer], min_length=3, max_length=3, max_attempts=1)

    assert result == {"a", "b", "c"}


def test_an_item_type_without_a_randomizer_is_refused_before_anything_is_generated() -> None:
    with pytest.raises(RandomizeError) as caught:
        randomize_set(set[NoRandomizer])

    assert caught.value.error_name == "RANDOMIZE_RESOLVE_NOT_FOUND_ERROR"


REFUSED = [
    ({"set_type": list[int]}, "RANDOMIZE_TYPE_ORIGIN_ERROR"),
    ({"set_type": set[int, str]}, "RANDOMIZE_TYPE_ARGS_ERROR"),
    ({"min_length": 1.0}, "RANDOMIZE_PARAM_TYPE_ERROR"),
    ({"max_length": "5"}, "RANDOMIZE_PARAM_TYPE_ERROR"),
    ({"max_attempts": True}, "RANDOMIZE_PARAM_TYPE_ERROR"),
    ({"min_length": -1}, "RANDOMIZE_PARAM_BOUNDS_ERROR"),
    ({"max_length": -1}, "RANDOMIZE_PARAM_BOUNDS_ERROR"),
    ({"max_attempts": -5}, "RANDOMIZE_PARAM_BOUNDS_ERROR"),
    ({"min_length": 4, "max_length": 1}, "RANDOMIZE_PARAM_RANGE_ERROR"),
]
REFUSED_IDS = ["origin", "args-len", "min-type", "max-type", "attempts-type", "min-negative", "max-negative", "attempts-negative", "range"]


@pytest.mark.parametrize(("kwargs", "error_name"), REFUSED, ids=REFUSED_IDS)
def test_a_bad_argument_is_refused_with_the_right_error_name(kwargs: dict[str, Any], error_name: str) -> None:
    kwargs = {"set_type": set[int], **kwargs}

    with pytest.raises(RandomizeError) as caught:
        randomize_set(**kwargs)

    assert caught.value.error_name == error_name


def test_the_bare_typing_set_is_treated_like_the_bare_set() -> None:
    result = randomize_set(Set, min_length=2, max_length=2)

    assert type(result) is set
    assert len(result) == 2
    assert all(type(item) is str for item in result)


def test_a_parametrized_typing_set_works() -> None:
    result = randomize_set(Set[int], min_length=2, max_length=2)

    assert len(result) == 2
    assert all(type(item) is int for item in result)
