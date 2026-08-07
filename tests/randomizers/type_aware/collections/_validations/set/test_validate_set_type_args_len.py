import pytest
from typing import Any, Dict, List, Set
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.type_aware.collections._validations.set import (
    validate_set_type_args_len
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
    ],
)
def test_valid_values(subtests, set_type) -> None:
    """Test happy path when set_type has exactly one type argument."""

    assert_function_valid_input(
        subtests,
        validate_set_type_args_len,
        valid_params=(set_type,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "set_type",
    [
        set,
        Set,
        set[str, int],
        Dict[str, int],
    ],
)
def test_invalid_values(subtests, set_type) -> None:
    """Test that set_type without one argument raises RandomizeError."""

    assert_exception_function(
        subtests,
        validate_set_type_args_len,

        invalid_params=(set_type,),
        exception_type=RandomizeError,

        error_name="INVALID TYPE ARGUMENTS",
        label="set_type",
        value=set_type,
        problem="The set_type does not define exactly one type argument.",
        expected="A set type with one argument (item_type).",
        how_to_fix=(
            "Provide a set type with exactly one argument.",
            "Example: set[str]",
        ),
        context="Validation of set_type argument length in randomize_set().",
        exception=TypeError,

        verbose=False
    )