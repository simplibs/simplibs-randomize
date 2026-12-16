from decimal import Decimal
from typing import Any

import pytest
from simplibs.randomize.exceptions import RandomizeError
from simplibs.randomize.randomizers.stand_alone.primitives import randomize_decimal


def test_the_defaults_give_a_decimal_in_the_default_range_with_two_digits() -> None:
    for _ in range(100):
        result = randomize_decimal()

        assert type(result) is Decimal
        assert Decimal("0") <= result <= Decimal("1000")
        assert result.as_tuple().exponent == -2


def test_decimal_bounds_on_the_grid_are_both_reached() -> None:
    results = {str(randomize_decimal(min_value=Decimal("1.00"), max_value=Decimal("1.03"))) for _ in range(300)}

    assert results == {"1.00", "1.01", "1.02", "1.03"}


def test_a_float_bound_is_read_the_way_it_is_written() -> None:
    assert {randomize_decimal(min_value=0.1, max_value=0.3, exponent=-1) for _ in range(200)} == {Decimal("0.1"), Decimal("0.2"), Decimal("0.3")}


def test_a_single_point_range_on_the_grid_gives_that_point() -> None:
    assert randomize_decimal(min_value=0.1, max_value=0.1, exponent=-1) == Decimal("0.1")


def test_the_exponent_decides_the_digits_of_the_result() -> None:
    assert str(randomize_decimal(min_value=1, max_value=1, exponent=-3)) == "1.000"


def test_exponent_zero_gives_whole_numbers() -> None:
    results = {randomize_decimal(min_value=1, max_value=3, exponent=0) for _ in range(100)}

    assert results == {Decimal("1"), Decimal("2"), Decimal("3")}
    assert all(value.as_tuple().exponent == 0 for value in results)


def test_a_range_around_zero_is_covered_on_both_sides() -> None:
    results = {str(randomize_decimal(min_value=-0.02, max_value=0.02, exponent=-2)) for _ in range(500)}

    assert results == {"-0.02", "-0.01", "0.00", "0.01", "0.02"}


def test_the_values_are_spread_evenly_over_the_grid() -> None:
    counts: dict[Decimal, int] = {}
    for _ in range(4000):
        value = randomize_decimal(min_value=0, max_value=Decimal("0.4"), exponent=-1)
        counts[value] = counts.get(value, 0) + 1

    assert len(counts) == 5
    assert all(600 < count < 1000 for count in counts.values())


@pytest.mark.parametrize(
    ("bound", "expected"),
    [(10**400, Decimal(10**400)), (1e30, Decimal("1E+30"))],
    ids=["huge-int", "1e30"],
)
def test_a_bound_that_does_not_fit_into_a_float_range_works(bound: Any, expected: Decimal) -> None:
    assert randomize_decimal(min_value=bound, max_value=bound, exponent=0) == expected


def test_decimal_bounds_may_be_beyond_the_float_range() -> None:
    result = randomize_decimal(min_value=Decimal("1E+400"), max_value=Decimal("1E+400"), exponent=0)

    assert result == Decimal("1E+400")


REFUSED = [
    ({"min_value": "1"}, "RANDOMIZE_PARAM_TYPE_ERROR"),
    ({"max_value": None}, "RANDOMIZE_PARAM_TYPE_ERROR"),
    ({"min_value": True}, "RANDOMIZE_PARAM_TYPE_ERROR"),
    ({"exponent": -2.5}, "RANDOMIZE_PARAM_TYPE_ERROR"),
    ({"exponent": False}, "RANDOMIZE_PARAM_TYPE_ERROR"),
    ({"min_value": Decimal("NaN")}, "RANDOMIZE_PARAM_NOT_FINITE_ERROR"),
    ({"max_value": Decimal("Infinity")}, "RANDOMIZE_PARAM_NOT_FINITE_ERROR"),
    ({"min_value": float("nan")}, "RANDOMIZE_PARAM_NOT_FINITE_ERROR"),
    ({"max_value": float("inf")}, "RANDOMIZE_PARAM_NOT_FINITE_ERROR"),
    ({"min_value": 100.0, "max_value": 50.0}, "RANDOMIZE_PARAM_RANGE_ERROR"),
    ({"min_value": Decimal("2"), "max_value": 1}, "RANDOMIZE_PARAM_RANGE_ERROR"),
    ({"exponent": 1}, "RANDOMIZE_PARAM_BOUNDS_ERROR"),
    ({"min_value": 0.001, "max_value": 0.004, "exponent": -2}, "RANDOMIZE_PARAM_NO_VALUE_ERROR"),
    ({"min_value": 10.5, "max_value": 10.5, "exponent": 0}, "RANDOMIZE_PARAM_NO_VALUE_ERROR"),
]
REFUSED_IDS = [
    "min-str", "max-none", "min-bool", "exponent-float", "exponent-bool",
    "min-decimal-nan", "max-decimal-inf", "min-float-nan", "max-float-inf",
    "min-above-max", "decimal-min-above-max", "exponent-positive",
    "empty-grid", "single-point-off-grid",
]


@pytest.mark.parametrize(("kwargs", "error_name"), REFUSED, ids=REFUSED_IDS)
def test_a_bad_argument_is_refused_with_the_right_error_name(kwargs: dict[str, Any], error_name: str) -> None:
    with pytest.raises(RandomizeError) as caught:
        randomize_decimal(**kwargs)

    assert caught.value.error_name == error_name


def test_the_arguments_are_keyword_only() -> None:
    with pytest.raises(TypeError):
        randomize_decimal(0, 1)  # type: ignore[misc]
