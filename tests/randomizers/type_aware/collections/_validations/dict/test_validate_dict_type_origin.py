import pytest
from typing import Any, Dict, List, Set
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.type_aware.collections._validations.dict import (
    validate_dict_type_origin
)
# Exception
from simplibs.randomize.exceptions import RandomizeError


# ---------------------------------------------------------
# 1) Test for happy path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "dict_type",
    [
        dict[str, int],
        Dict[str, Any],
        dict[int, str],
        dict,
        Dict,
    ],
)
def test_valid_values(subtests, dict_type) -> None:
    """Test happy path when dict_type has dict as its origin."""

    assert_function_valid_input(
        subtests,
        validate_dict_type_origin,
        valid_params=(dict_type,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "dict_type",
    [
        list[str],
        List[int],
        set[str],
        Set[Any],
        int,
        str,
    ],
)
def test_invalid_values(subtests, dict_type) -> None:
    """Test that dict_type without dict origin raises RandomizeError."""

    assert_exception_function(
        subtests,
        validate_dict_type_origin,

        invalid_params=(dict_type,),
        exception_type=RandomizeError,

        error_name="INVALID TARGET TYPE",
        label="dict_type",
        value=dict_type,
        problem="The dict_type origin is not 'dict'.",
        expected="A parameterized dict type such as dict[str, int].",
        how_to_fix=(
            "Ensure that you pass a parameterized dict type.",
            "Example: randomize_dict(dict[str, int])",
        ),
        context="Validation of dict_type origin in randomize_dict().",
        exception=TypeError,

        verbose=False
    )