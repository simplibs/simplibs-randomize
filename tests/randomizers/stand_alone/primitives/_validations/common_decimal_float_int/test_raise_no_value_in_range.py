from decimal import Decimal
from typing import Any

import pytest
from simplibs.exception.testing import assert_exception_function
from simplibs.randomize.exceptions import RandomizeError
from simplibs.randomize.randomizers.stand_alone.primitives._validations.common_decimal_float_int import raise_no_value_in_range

CASES = [
    ("float", 0.001, 0.004, "ndigits", 2),
    ("float", 5.12345, 5.12345, "ndigits", 3),
    ("decimal", Decimal("0.001"), Decimal("0.004"), "exponent", -2),
    ("decimal", 10.5, 10.5, "exponent", 0),
]
IDS = ["float-narrow", "float-single-point", "decimal-narrow", "decimal-single-point"]


@pytest.mark.parametrize(("type_name", "min_value", "max_value", "precision_name", "precision_value"), CASES, ids=IDS)
def test_raise_no_value_in_range_contract(
    subtests: Any, type_name: str, min_value: Any, max_value: Any, precision_name: str, precision_value: int
) -> None:
    exc = assert_exception_function(
        subtests,
        raise_no_value_in_range,
        invalid_params=(type_name, min_value, max_value, precision_name, precision_value),
        exception_type=RandomizeError,
        error_name="RANDOMIZE_PARAM_NO_VALUE_ERROR",
        label=f"{precision_name} / range",
        value=(min_value, max_value),
        problem=(
            f"No value with {precision_name}={precision_value} lies between min_value ({min_value!r}) and max_value ({max_value!r}).",
            "The range is narrower than the step of the requested precision and contains none of its values.",
        ),
        expected=f"A range that contains at least one value of the precision given by {precision_name}.",
        how_to_fix=(
            "Widen the range between min_value and max_value.",
            f"Or request a finer precision: increase {precision_name} (for float and decimal alike, a smaller step).",
            f"Example: randomize_{type_name}(min_value={min_value!r}, max_value={max_value!r}, {precision_name}=...)",
        ),
        context=f"Selection of a value on the precision grid in randomize_{type_name}().",
        exception=ValueError,
        verbose=False,
    )

    assert isinstance(exc, ValueError)
