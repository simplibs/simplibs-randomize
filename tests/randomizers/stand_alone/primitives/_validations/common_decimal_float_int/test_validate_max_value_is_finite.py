from decimal import Decimal
from typing import Any

import pytest
from simplibs.exception.testing import assert_exception_function
from simplibs.randomize.exceptions import RandomizeError
from simplibs.randomize.randomizers.stand_alone.primitives._validations.common_decimal_float_int import validate_max_value_is_finite

REFUSED = [
    (float("inf"), "float"), (float("-inf"), "float"), (float("nan"), "float"), (10**400, "float"), (-(10**400), "float"),
    (float("inf"), "decimal"), (float("nan"), "decimal"),
]
REFUSED_IDS = ["float-inf", "float-minus-inf", "float-nan", "float-huge-int", "float-minus-huge-int", "decimal-inf", "decimal-nan"]


@pytest.mark.parametrize(("max_value", "type_name"), REFUSED, ids=REFUSED_IDS)
def test_validate_max_value_is_finite_contract(subtests: Any, max_value: Any, type_name: str) -> None:
    exc = assert_exception_function(
        subtests,
        validate_max_value_is_finite,
        invalid_params=(max_value, type_name),
        valid_params=(1.5, type_name),
        exception_type=RandomizeError,
        error_name="RANDOMIZE_PARAM_NOT_FINITE_ERROR",
        label="max_value",
        value=max_value,
        problem=f"The max_value {max_value!r} is not a finite number that randomize_{type_name}() can work with.",
        expected="A finite number (no nan, no infinity" + (", and not bigger than a float can hold)." if type_name == "float" else ")."),
        how_to_fix=(
            "Pass a finite value for max_value.",
            f"Example: randomize_{type_name}(max_value=1000)",
        ),
        context=f"Validation of 'max_value' parameter in randomize_{type_name}().",
        exception=ValueError,
        verbose=False,
    )

    assert isinstance(exc, ValueError)


@pytest.mark.parametrize("decimal_value", [Decimal("NaN"), Decimal("sNaN"), Decimal("Infinity"), Decimal("-Infinity")], ids=["nan", "snan", "inf", "minus-inf"])
def test_a_non_finite_decimal_is_refused(decimal_value: Decimal) -> None:
    with pytest.raises(RandomizeError) as caught:
        validate_max_value_is_finite(decimal_value, "decimal")

    assert caught.value.error_name == "RANDOMIZE_PARAM_NOT_FINITE_ERROR"


ACCEPTED = [
    (0, "float"), (-1.5, "float"), (1.7976931348623157e308, "float"), (-1.7976931348623157e308, "float"),
    (10**400, "decimal"), (1e30, "decimal"), (Decimal("-1.5"), "decimal"), (Decimal("1E+400"), "decimal"), (7, "int"), (10**400, "int"),
]
ACCEPTED_IDS = ["float-zero", "float-float", "float-max", "float-minus-max", "decimal-huge-int", "decimal-1e30", "decimal-decimal", "decimal-huge-decimal", "int-int", "int-huge"]


@pytest.mark.parametrize(("max_value", "type_name"), ACCEPTED, ids=ACCEPTED_IDS)
def test_a_finite_number_passes(max_value: Any, type_name: str) -> None:
    validate_max_value_is_finite(max_value, type_name)
