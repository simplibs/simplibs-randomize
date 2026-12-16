import sys
from decimal import Decimal
from typing import Any

import pytest
from simplibs.randomize.exceptions import RandomizeError
from simplibs.randomize.randomizers.stand_alone.primitives import randomize_float


def decimals_of(value: float) -> int:
    return max(0, -Decimal(repr(value)).as_tuple().exponent)


def test_the_defaults_give_a_float_in_the_default_range_with_two_digits() -> None:
    for _ in range(100):
        result = randomize_float()

        assert type(result) is float
        assert 0.0 <= result <= 1000.0
        assert decimals_of(result) <= 2


def test_a_range_with_both_bounds_on_the_grid_reaches_both_of_them() -> None:
    assert {randomize_float(min_value=0.1, max_value=0.5, ndigits=1) for _ in range(300)} == {0.1, 0.2, 0.3, 0.4, 0.5}


def test_the_values_are_spread_evenly_over_the_grid_and_the_edges_are_not_rarer() -> None:
    counts: dict[float, int] = {}
    for _ in range(4000):
        value = randomize_float(min_value=0.0, max_value=0.4, ndigits=1)
        counts[value] = counts.get(value, 0) + 1

    assert set(counts) == {0.0, 0.1, 0.2, 0.3, 0.4}
    assert all(600 < count < 1000 for count in counts.values())


def test_ndigits_zero_gives_whole_numbers_as_floats() -> None:
    results = {randomize_float(min_value=1, max_value=3, ndigits=0) for _ in range(100)}

    assert results == {1.0, 2.0, 3.0}
    assert all(type(value) is float for value in results)


def test_integer_bounds_still_give_a_float() -> None:
    assert type(randomize_float(min_value=1, max_value=1, ndigits=0)) is float


def test_a_single_point_range_on_the_grid_gives_that_point() -> None:
    assert randomize_float(min_value=0.1, max_value=0.1, ndigits=1) == 0.1


def test_a_range_around_zero_is_covered_on_both_sides() -> None:
    assert {randomize_float(min_value=-0.02, max_value=0.02, ndigits=2) for _ in range(400)} == {-0.02, -0.01, 0.0, 0.01, 0.02}


def test_the_value_never_leaves_the_range() -> None:
    for _ in range(300):
        assert 5.01 <= randomize_float(min_value=5.005, max_value=5.095, ndigits=2) <= 5.09


@pytest.mark.parametrize(
    ("min_value", "max_value"),
    [(-1e308, 1e308), (sys.float_info.max, sys.float_info.max), (-sys.float_info.max, -sys.float_info.max)],
    ids=["almost-the-whole-float-range", "max", "minus-max"],
)
def test_bounds_at_the_edge_of_the_float_range_work(min_value: float, max_value: float) -> None:
    result = randomize_float(min_value=min_value, max_value=max_value, ndigits=0)

    assert min_value <= result <= max_value


REFUSED = [
    ({"min_value": "1"}, "RANDOMIZE_PARAM_TYPE_ERROR"),
    ({"max_value": None}, "RANDOMIZE_PARAM_TYPE_ERROR"),
    ({"min_value": True}, "RANDOMIZE_PARAM_TYPE_ERROR"),
    ({"max_value": Decimal("1")}, "RANDOMIZE_PARAM_TYPE_ERROR"),
    ({"ndigits": 1.5}, "RANDOMIZE_PARAM_TYPE_ERROR"),
    ({"ndigits": True}, "RANDOMIZE_PARAM_TYPE_ERROR"),
    ({"max_value": float("inf")}, "RANDOMIZE_PARAM_NOT_FINITE_ERROR"),
    ({"min_value": float("-inf")}, "RANDOMIZE_PARAM_NOT_FINITE_ERROR"),
    ({"min_value": float("nan")}, "RANDOMIZE_PARAM_NOT_FINITE_ERROR"),
    ({"max_value": 10**400}, "RANDOMIZE_PARAM_NOT_FINITE_ERROR"),
    ({"min_value": 50.0, "max_value": 10.0}, "RANDOMIZE_PARAM_RANGE_ERROR"),
    ({"ndigits": -1}, "RANDOMIZE_PARAM_BOUNDS_ERROR"),
    ({"min_value": 0.001, "max_value": 0.004, "ndigits": 2}, "RANDOMIZE_PARAM_NO_VALUE_ERROR"),
    ({"min_value": 5.12345, "max_value": 5.12345, "ndigits": 3}, "RANDOMIZE_PARAM_NO_VALUE_ERROR"),
]
REFUSED_IDS = [
    "min-str", "max-none", "min-bool", "max-decimal", "ndigits-float", "ndigits-bool",
    "max-inf", "min-minus-inf", "min-nan", "max-too-big-for-float", "min-above-max", "ndigits-negative",
    "empty-grid", "single-point-off-grid",
]


@pytest.mark.parametrize(("kwargs", "error_name"), REFUSED, ids=REFUSED_IDS)
def test_a_bad_argument_is_refused_with_the_right_error_name(kwargs: dict[str, Any], error_name: str) -> None:
    with pytest.raises(RandomizeError) as caught:
        randomize_float(**kwargs)

    assert caught.value.error_name == error_name


def test_the_arguments_are_keyword_only() -> None:
    with pytest.raises(TypeError):
        randomize_float(0.0, 1.0)  # type: ignore[misc]
