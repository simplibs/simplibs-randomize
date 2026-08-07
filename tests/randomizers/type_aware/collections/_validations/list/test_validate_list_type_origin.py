import pytest
from typing import Any, Dict, List, Set
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.type_aware.collections._validations.list import (
    validate_list_type_origin
)
# Exception
from simplibs.randomize.exceptions import RandomizeError


# ---------------------------------------------------------
# 1) Test for happy path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "list_type",
    [
        list[str],
        List[Any],
        list[int],
        list,
        List,
    ],
)
def test_valid_values(subtests, list_type) -> None:
    """Test happy path when list_type has list as its origin."""

    assert_function_valid_input(
        subtests,
        validate_list_type_origin,
        valid_params=(list_type,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "list_type",
    [
        dict[str, int],
        Dict[str, Any],
        set[str],
        Set[Any],
        int,
        str,
    ],
)
def test_invalid_values(subtests, list_type) -> None:
    """Test that list_type without list origin raises RandomizeError."""

    assert_exception_function(
        subtests,
        validate_list_type_origin,

        invalid_params=(list_type,),
        exception_type=RandomizeError,

        error_name="INVALID TARGET TYPE",
        label="list_type",
        value=list_type,
        problem="The list_type origin is not 'list'.",
        expected="A parameterized list type such as list[str].",
        how_to_fix=(
            "Ensure that you pass a parameterized list type.",
            "Example: randomize_list(list[str])",
        ),
        context="Validation of list_type origin in randomize_list().",
        exception=TypeError,

        verbose=False
    )