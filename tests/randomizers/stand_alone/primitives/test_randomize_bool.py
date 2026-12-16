from typing import Any

import pytest
from simplibs.randomize.exceptions import RandomizeError
from simplibs.randomize.randomizers.stand_alone.primitives import randomize_bool


def test_the_default_gives_a_bool_and_both_values_appear() -> None:
    results = [randomize_bool() for _ in range(200)]

    assert all(type(result) is bool for result in results)
    assert set(results) == {True, False}


@pytest.mark.parametrize("true_probability", [1, 1.0], ids=["int", "float"])
def test_probability_one_always_gives_true(true_probability: float) -> None:
    assert all(randomize_bool(true_probability=true_probability) is True for _ in range(100))


@pytest.mark.parametrize("true_probability", [0, 0.0], ids=["int", "float"])
def test_probability_zero_always_gives_false(true_probability: float) -> None:
    assert all(randomize_bool(true_probability=true_probability) is False for _ in range(100))


def test_the_probability_decides_the_share_of_true() -> None:
    results = [randomize_bool(true_probability=0.8) for _ in range(2000)]

    assert 0.72 < results.count(True) / len(results) < 0.88


REFUSED = [
    ({"true_probability": "0.5"}, "RANDOMIZE_PARAM_TYPE_ERROR"),
    ({"true_probability": None}, "RANDOMIZE_PARAM_TYPE_ERROR"),
    ({"true_probability": True}, "RANDOMIZE_PARAM_TYPE_ERROR"),
    ({"true_probability": False}, "RANDOMIZE_PARAM_TYPE_ERROR"),
    ({"true_probability": 1.5}, "RANDOMIZE_PARAM_BOUNDS_ERROR"),
    ({"true_probability": -0.1}, "RANDOMIZE_PARAM_BOUNDS_ERROR"),
    ({"true_probability": 2}, "RANDOMIZE_PARAM_BOUNDS_ERROR"),
    ({"true_probability": -1}, "RANDOMIZE_PARAM_BOUNDS_ERROR"),
]
REFUSED_IDS = ["str", "none", "true", "false", "above-one", "below-zero", "int-above-one", "int-below-zero"]


@pytest.mark.parametrize(("kwargs", "error_name"), REFUSED, ids=REFUSED_IDS)
def test_a_bad_argument_is_refused_with_the_right_error_name(kwargs: dict[str, Any], error_name: str) -> None:
    with pytest.raises(RandomizeError) as caught:
        randomize_bool(**kwargs)

    assert caught.value.error_name == error_name


def test_the_argument_is_keyword_only() -> None:
    with pytest.raises(TypeError):
        randomize_bool(0.5)  # type: ignore[misc]
