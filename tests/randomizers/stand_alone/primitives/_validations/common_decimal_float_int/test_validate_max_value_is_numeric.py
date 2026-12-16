from decimal import Decimal
from typing import Any

import pytest
from simplibs.exception.testing import assert_exception_function
from simplibs.randomize.exceptions import RandomizeError
from simplibs.randomize.randomizers.stand_alone.primitives._validations.common_decimal_float_int import validate_max_value_is_numeric

REFUSED = [
    ("0.0", "float"), (None, "float"), (True, "float"), (False, "float"), ([1], "float"), (Decimal("1"), "float"), (1 + 0j, "float"),
    ("0.0", "decimal"), (None, "decimal"), (True, "decimal"), ([1], "decimal"), (1 + 0j, "decimal"),
    ("0.0", "int"), (Decimal("1"), "int"),
]
REFUSED_IDS = [
    "float-str", "float-none", "float-true", "float-false", "float-list", "float-decimal", "float-complex",
    "decimal-str", "decimal-none", "decimal-true", "decimal-list", "decimal-complex",
    "int-str", "int-decimal",
]


@pytest.mark.parametrize(("max_value", "type_name"), REFUSED, ids=REFUSED_IDS)
def test_validate_max_value_is_numeric_contract(subtests: Any, max_value: Any, type_name: str) -> None:
    func_name = f"randomize_{type_name}"
    expected_types = "float, int or Decimal" if type_name == "decimal" else "float or int"

    exc = assert_exception_function(
        subtests,
        validate_max_value_is_numeric,
        invalid_params=(max_value, type_name),
        valid_params=(1.5, type_name),
        exception_type=RandomizeError,
        error_name="RANDOMIZE_PARAM_TYPE_ERROR",
        label="max_value",
        value=max_value,
        problem=f"Expected {expected_types}, but received {type(max_value).__name__}.",
        expected=f"A numeric value ({expected_types}) for max_value.",
        how_to_fix=(
            "Ensure you pass a float or integer for max_value.",
            f"Example: {func_name}(max_value=1000.0)",
        ),
        context=f"Validation of 'max_value' parameter type in {func_name}().",
        exception=TypeError,
        verbose=False,
    )

    assert isinstance(exc, TypeError)


ACCEPTED = [(0, "float"), (0.5, "float"), (-3, "int"), (10**400, "float"), (0, "decimal"), (1.5, "decimal"), (Decimal("1.5"), "decimal"), (Decimal("NaN"), "decimal")]
ACCEPTED_IDS = ["float-int", "float-float", "int-int", "float-huge-int", "decimal-int", "decimal-float", "decimal-decimal", "decimal-nan-decimal"]


@pytest.mark.parametrize(("max_value", "type_name"), ACCEPTED, ids=ACCEPTED_IDS)
def test_the_accepted_types_pass_whatever_their_value(max_value: Any, type_name: str) -> None:
    validate_max_value_is_numeric(max_value, type_name)
