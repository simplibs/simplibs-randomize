import pytest
from typing import Any, Dict, List
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.type_aware.collections._validations.dict import (
    validate_dict_type_args_len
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
    ],
)
def test_valid_values(subtests: Any, dict_type: Any) -> None:
    assert_function_valid_input(
        subtests,
        validate_dict_type_args_len,
        valid_params=(dict_type,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "dict_type",
    [
        dict,
        Dict,
        dict[str],
        dict[str, int, str],
        List[str],
    ],
)
def test_invalid_values(subtests: Any, dict_type: Any) -> None:
    assert_exception_function(
        subtests,
        validate_dict_type_args_len,

        invalid_params=(dict_type,),
        exception_type=RandomizeError,

        error_name="RANDOMIZE_TYPE_ARGS_ERROR",
        label="dict_type",
        value=dict_type,
        problem="The dict_type does not define exactly two type arguments.",
        expected="A dict type with two arguments (key_type, value_type).",
        how_to_fix=(
            "Provide a dict type with exactly two arguments.",
            "Example: dict[str, int]",
        ),
        context="Validation of dict_type argument length in randomize_dict().",
        exception=TypeError,

        verbose=False
    )