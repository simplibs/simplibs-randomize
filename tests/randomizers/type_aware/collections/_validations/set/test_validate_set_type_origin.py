import pytest
from typing import Any, Dict, List, Set
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.type_aware.collections._validations.set import (
    validate_set_type_origin
)
# Exception
from simplibs.randomize.exceptions import RandomizeError


# ---------------------------------------------------------
# 1) Test for happy path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "set_type",
    [
        set[str],
        Set[Any],
        set[int],
        set,
        Set,
    ],
)
def test_valid_values(subtests, set_type) -> None:
    """Test happy path when set_type has set as its origin."""

    assert_function_valid_input(
        subtests,
        validate_set_type_origin,
        valid_params=(set_type,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "set_type",
    [
        dict[str, int],
        Dict[str, Any],
        list[str],
        List[Any],
        int,
        str,
    ],
)
def test_invalid_values(subtests, set_type) -> None:
    """Test that set_type without set origin raises RandomizeError."""

    assert_exception_function(
        subtests,
        validate_set_type_origin,

        invalid_params=(set_type,),
        exception_type=RandomizeError,

        error_name="INVALID TARGET TYPE",
        label="set_type",
        value=set_type,
        problem="The set_type origin is not 'set'.",
        expected="A parameterized set type such as set[str].",
        how_to_fix=(
            "Ensure that you pass a parameterized set type.",
            "Example: randomize_set(set[str])",
        ),
        context="Validation of set_type origin in randomize_set().",
        exception=TypeError,

        verbose=False
    )