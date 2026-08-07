import pytest
from typing import Any, Dict, List, Tuple
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.type_aware.collections._validations.tuple import (
    validate_tuple_type_origin
)
# Exception
from simplibs.randomize.exceptions import RandomizeError


# ---------------------------------------------------------
# 1) Test for happy path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "tuple_type",
    [
        tuple[str],
        Tuple[Any],
        tuple[int, float, str],
        tuple,
        Tuple,
    ],
)
def test_valid_values(subtests, tuple_type) -> None:
    """Test happy path when tuple_type has tuple as its origin."""

    assert_function_valid_input(
        subtests,
        validate_tuple_type_origin,
        valid_params=(tuple_type,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "tuple_type",
    [
        list[str],
        List[Any],
        dict[str, int],
        Dict[str, Any],
        int,
        str,
    ],
)
def test_invalid_values(subtests, tuple_type) -> None:
    """Test that tuple_type without tuple origin raises RandomizeError."""

    assert_exception_function(
        subtests,
        validate_tuple_type_origin,

        invalid_params=(tuple_type,),
        exception_type=RandomizeError,

        error_name="INVALID TARGET TYPE",
        label="tuple_type",
        value=tuple_type,
        problem="The tuple_type origin is not 'tuple'.",
        expected="A parameterized tuple type such as tuple[str, int].",
        how_to_fix=(
            "Ensure that you pass a parameterized tuple type.",
            "Example: randomize_tuple(tuple[str, int])",
        ),
        context="Validation of tuple_type origin in randomize_tuple().",
        exception=TypeError,

        verbose=False
    )