import pytest
from typing import Any, Dict, List
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.type_aware.collections._validations.list import (
    validate_list_type_args_len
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
    ],
)
def test_valid_values(subtests, list_type) -> None:
    """Test happy path when list_type has exactly one type argument."""

    assert_function_valid_input(
        subtests,
        validate_list_type_args_len,
        valid_params=(list_type,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "list_type",
    [
        list,
        List,
        list[str, int],
        Dict[str, int],
    ],
)
def test_invalid_values(subtests, list_type) -> None:
    """Test that list_type without one argument raises RandomizeError."""

    assert_exception_function(
        subtests,
        validate_list_type_args_len,

        invalid_params=(list_type,),
        exception_type=RandomizeError,

        error_name="INVALID TYPE ARGUMENTS",
        label="list_type",
        value=list_type,
        problem="The list_type does not define exactly one type argument.",
        expected="A list type with one argument (item_type).",
        how_to_fix=(
            "Provide a list type with exactly one argument.",
            "Example: list[str]",
        ),
        context="Validation of list_type argument length in randomize_list().",
        exception=TypeError,

        verbose=False
    )