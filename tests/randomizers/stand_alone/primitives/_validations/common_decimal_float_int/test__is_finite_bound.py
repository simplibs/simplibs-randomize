import sys
from decimal import Decimal
from typing import Any

import pytest
from simplibs.randomize.randomizers.stand_alone.primitives._validations.common_decimal_float_int._is_finite_bound import _is_finite_bound

CASES = [
    # (value, type_name, expected)
    (Decimal("1.5"), "decimal", True),
    (Decimal("-1E+400"), "decimal", True),
    (Decimal("NaN"), "decimal", False),
    (Decimal("sNaN"), "decimal", False),
    (Decimal("Infinity"), "decimal", False),
    (Decimal("-Infinity"), "decimal", False),
    (Decimal("1E+400"), "float", True),
    (0, "float", True),
    (1.5, "float", True),
    (sys.float_info.max, "float", True),
    (-sys.float_info.max, "float", True),
    (float("inf"), "float", False),
    (float("-inf"), "float", False),
    (float("nan"), "float", False),
    (10**308, "float", True),
    (10**400, "float", False),
    (-(10**400), "float", False),
    (1.5, "decimal", True),
    (10**400, "decimal", True),
    (float("inf"), "decimal", False),
    (float("-inf"), "decimal", False),
    (float("nan"), "decimal", False),
    (3, "int", True),
    (10**400, "int", True),
]
IDS = [
    "decimal-decimal", "decimal-huge-decimal", "decimal-nan", "decimal-snan", "decimal-inf", "decimal-minus-inf",
    "float-huge-decimal", "float-zero", "float-float", "float-max", "float-minus-max", "float-inf", "float-minus-inf", "float-nan",
    "float-big-int", "float-huge-int", "float-minus-huge-int",
    "decimal-float", "decimal-huge-int", "decimal-float-inf", "decimal-float-minus-inf", "decimal-float-nan",
    "int-int", "int-huge-int",
]


@pytest.mark.parametrize(("value", "type_name", "expected"), CASES, ids=IDS)
def test_a_bound_is_usable_only_when_it_is_finite(value: Any, type_name: str, expected: bool) -> None:
    assert _is_finite_bound(value, type_name) is expected
