import pytest
from typing import Any, Dict, List, Tuple
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.type_aware.collections._validations.tuple import (
    validate_tuple_type_args_not_empty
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
        Tuple[str, int],
    ],
)
def test_valid_values(subtests, tuple_type) -> None:
    """Test happy path when tuple_type defines at least one type argument."""

    assert_function_valid_input(
        subtests,
        validate_tuple_type_args_not_empty,
        valid_params=(tuple_type,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "tuple_type",
    [
        tuple,
        Tuple,
    ],
)
def test_invalid_values(subtests, tuple_type) -> None:
    """Test that tuple_type without type arguments raises RandomizeError."""

    assert_exception_function(
        subtests,
        validate_tuple_type_args_not_empty,

        invalid_params=(tuple_type,),
        exception_type=RandomizeError,

        error_name="INVALID TYPE ARGUMENTS",
        label="tuple_type",
        value=tuple_type,
        problem="The tuple_type does not define any type arguments.",
        expected="A tuple type with at least one argument.",
        how_to_fix=(
            "Provide a tuple type with one or more arguments.",
            "Example: tuple[str]",
            "Example: tuple[int, float, str]",
        ),
        context="Validation of tuple_type argument count in randomize_tuple().",
        exception=TypeError,

        verbose=False
    )