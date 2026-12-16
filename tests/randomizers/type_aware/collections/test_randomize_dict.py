from enum import Enum
from typing import Any, Dict

import pytest
from simplibs.randomize.exceptions import RandomizeError
from simplibs.randomize.randomizers.type_aware.collections import randomize_dict
from simplibs.randomize.registry import RANDOMIZERS, LocalRegistry


class Color(Enum):
    RED = 1
    GREEN = 2
    BLUE = 3


class NoRandomizer:
    pass


def test_a_bare_dict_gives_a_dict_of_strings() -> None:
    for _ in range(20):
        result = randomize_dict(dict, min_length=1, max_length=2)

        assert type(result) is dict
        assert 1 <= len(result) <= 2
        assert all(type(key) is str and type(value) is str for key, value in result.items())


@pytest.mark.parametrize(
    ("key_type", "value_type"),
    [(str, int), (int, str), (Color, float), (str, bool)],
    ids=["str-int", "int-str", "enum-float", "str-bool"],
)
def test_the_keys_and_the_values_have_the_types_of_the_argument(key_type: Any, value_type: Any) -> None:
    result = randomize_dict(dict[key_type, value_type], min_length=2, max_length=2)

    assert len(result) == 2
    assert all(type(key) is key_type and type(value) is value_type for key, value in result.items())


def test_the_length_stays_in_the_range_and_both_ends_are_reached() -> None:
    lengths = {len(randomize_dict(dict[str, int], min_length=2, max_length=4)) for _ in range(200)}

    assert lengths == {2, 3, 4}


def test_zero_length_bounds_give_an_empty_dict() -> None:
    assert randomize_dict(dict[str, int], min_length=0, max_length=0) == {}


def test_a_dict_of_hundreds_of_keys_is_possible() -> None:
    result = randomize_dict(dict[int, int], min_length=500, max_length=500)

    assert len(result) == 500


def test_custom_randomizers_are_used_for_keys_and_values() -> None:
    keys = iter(["a", "b", "c"])
    RANDOMIZERS[NoRandomizer] = lambda *_: next(keys)

    assert randomize_dict(dict[NoRandomizer, int], min_length=3, max_length=3).keys() == {"a", "b", "c"}


def test_the_values_of_a_nested_type_are_generated_by_randomize() -> None:
    result = randomize_dict(dict[str, list[int]], min_length=2, max_length=2)

    assert len(result) == 2
    for value in result.values():
        assert type(value) is list
        assert value and all(type(item) is int for item in value)


def test_a_local_registry_reaches_the_values() -> None:
    with LocalRegistry() as registry:
        registry[Color] = lambda *_: Color.GREEN

        assert set(randomize_dict(dict[str, Color], min_length=2, max_length=2).values()) == {Color.GREEN}


def test_a_constant_key_gives_one_entry_when_one_is_enough() -> None:
    RANDOMIZERS[NoRandomizer] = lambda *_: "same"

    assert randomize_dict(dict[NoRandomizer, int], min_length=1, max_length=1, max_attempts=3).keys() == {"same"}


def test_a_dict_with_too_few_distinct_keys_is_refused_and_does_not_return_a_shorter_one() -> None:
    RANDOMIZERS[NoRandomizer] = lambda *_: "same"

    with pytest.raises(RandomizeError) as caught:
        randomize_dict(dict[NoRandomizer, int], min_length=2, max_length=3, max_attempts=5)

    assert caught.value.error_name == "RANDOMIZE_COLLECTION_MIN_LENGTH_ERROR"
    assert isinstance(caught.value, ValueError)


def test_the_duplicate_counter_restarts_after_every_new_key() -> None:
    sequence = iter(["a", "a", "b", "b", "c", "c"])
    RANDOMIZERS[NoRandomizer] = lambda *_: next(sequence)

    result = randomize_dict(dict[NoRandomizer, int], min_length=3, max_length=3, max_attempts=1)

    assert result.keys() == {"a", "b", "c"}


@pytest.mark.parametrize("missing", ["key", "value"])
def test_a_type_without_a_randomizer_is_refused_before_anything_is_generated(missing: str) -> None:
    dict_type = dict[NoRandomizer, int] if missing == "key" else dict[int, NoRandomizer]

    with pytest.raises(RandomizeError) as caught:
        randomize_dict(dict_type)

    assert caught.value.error_name == "RANDOMIZE_RESOLVE_NOT_FOUND_ERROR"


REFUSED = [
    ({"dict_type": list[int]}, "RANDOMIZE_TYPE_ORIGIN_ERROR"),
    ({"dict_type": dict[str]}, "RANDOMIZE_TYPE_ARGS_ERROR"),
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
    kwargs = {"dict_type": dict[str, int], **kwargs}

    with pytest.raises(RandomizeError) as caught:
        randomize_dict(**kwargs)

    assert caught.value.error_name == error_name


def test_the_bare_typing_dict_is_treated_like_the_bare_dict() -> None:
    result = randomize_dict(Dict, min_length=2, max_length=2)

    assert type(result) is dict
    assert len(result) == 2
    assert all(type(key) is str and type(value) is str for key, value in result.items())


def test_a_parametrized_typing_dict_works() -> None:
    result = randomize_dict(Dict[str, int], min_length=2, max_length=2)

    assert len(result) == 2
    assert all(type(key) is str and type(value) is int for key, value in result.items())
