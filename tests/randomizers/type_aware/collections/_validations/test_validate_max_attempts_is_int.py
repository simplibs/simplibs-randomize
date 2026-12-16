from typing import Any

import pytest
from simplibs.exception.testing import assert_exception_function
from simplibs.randomize.exceptions import RandomizeError
from simplibs.randomize.randomizers.type_aware.collections._validations import validate_max_attempts_is_int

INVALID_VALUES = [50.0, "50", None, True, [50]]
INVALID_IDS = ["float", "str", "none", "bool", "list"]


@pytest.mark.parametrize("type_name", ["set", "dict"])
@pytest.mark.parametrize("max_attempts", INVALID_VALUES, ids=INVALID_IDS)
def test_validate_max_attempts_is_int_contract(subtests: Any, max_attempts: Any, type_name: str) -> None:
    func_name = f"randomize_{type_name}"

    exc = assert_exception_function(
        subtests,
        validate_max_attempts_is_int,
        invalid_params=(max_attempts, type_name),
        valid_params=(50, type_name),
        exception_type=RandomizeError,
        error_name="RANDOMIZE_PARAM_TYPE_ERROR",
        label="max_attempts",
        value=max_attempts,
        problem=f"Expected an int, but received {type(max_attempts).__name__}.",
        expected="A non-negative integer representing how many consecutive duplicate draws are tolerated.",
        how_to_fix=(
            "Ensure you pass an integer value for max_attempts.",
            f"Example: {func_name}(..., max_attempts=50)",
        ),
        context=f"Validation of 'max_attempts' parameter type in {func_name}().",
        exception=TypeError,
        verbose=False,
    )

    assert isinstance(exc, TypeError)


@pytest.mark.parametrize("max_attempts", [0, 1, 50, 1000])
def test_every_int_is_accepted(max_attempts: int) -> None:
    validate_max_attempts_is_int(max_attempts, "set")
