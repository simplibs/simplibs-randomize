from typing import Any

import pytest
from simplibs.exception.testing import assert_exception_function
from simplibs.randomize.exceptions import RandomizeError
from simplibs.randomize.randomizers.type_aware.collections._validations import validate_max_attempts_is_non_negative


@pytest.mark.parametrize("type_name", ["set", "dict"])
@pytest.mark.parametrize("max_attempts", [-1, -10, -50])
def test_validate_max_attempts_is_non_negative_contract(subtests: Any, max_attempts: int, type_name: str) -> None:
    func_name = f"randomize_{type_name}"

    exc = assert_exception_function(
        subtests,
        validate_max_attempts_is_non_negative,
        invalid_params=(max_attempts, type_name),
        valid_params=(0, type_name),
        exception_type=RandomizeError,
        error_name="RANDOMIZE_PARAM_BOUNDS_ERROR",
        label="max_attempts",
        value=max_attempts,
        problem=f"The max_attempts value {max_attempts} cannot be negative.",
        expected="An integer greater than or equal to 0.",
        how_to_fix=("Provide a max_attempts value that is 0 or greater.",),
        context=f"Validation of 'max_attempts' parameter bounds in {func_name}().",
        exception=ValueError,
        verbose=False,
    )

    assert isinstance(exc, ValueError)


@pytest.mark.parametrize("max_attempts", [0, 1, 50, 1000])
def test_every_non_negative_value_is_accepted(max_attempts: int) -> None:
    validate_max_attempts_is_non_negative(max_attempts, "dict")
