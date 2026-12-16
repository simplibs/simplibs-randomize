from decimal import Decimal
from typing import Any

import pytest
from simplibs.randomize.randomizers.stand_alone.primitives._tools import to_decimal

CASES = [
    (0.1, Decimal("0.1")),
    (0.5, Decimal("0.5")),
    (1000.0, Decimal("1000.0")),
    (-2.25, Decimal("-2.25")),
    (1e30, Decimal("1E+30")),
    (5, Decimal("5")),
    (-7, Decimal("-7")),
    (0, Decimal("0")),
    (10**400, Decimal(10**400)),
]
IDS = ["tenth", "half", "thousand", "negative", "1e30", "int", "negative-int", "zero", "huge-int"]


@pytest.mark.parametrize(("value", "expected"), CASES, ids=IDS)
def test_a_number_is_read_the_way_it_is_written(value: Any, expected: Decimal) -> None:
    result = to_decimal(value)

    assert type(result) is Decimal
    assert result == expected


def test_a_float_is_not_expanded_to_its_binary_value() -> None:
    assert to_decimal(0.1) == Decimal("0.1")
    assert to_decimal(0.1) != Decimal(0.1)


def test_a_decimal_is_returned_unchanged() -> None:
    value = Decimal("1.230")

    assert to_decimal(value) is value
    assert str(to_decimal(value)) == "1.230"


def test_a_negative_zero_float_keeps_its_sign() -> None:
    assert to_decimal(-0.0).is_signed()
