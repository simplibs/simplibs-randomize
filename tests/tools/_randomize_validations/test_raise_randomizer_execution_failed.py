import pytest
from typing import Any
# Test tools
from simplibs.exception.testing import (
    assert_exception_function,
)
# Tested file
from simplibs.randomize.tools._randomize_validations.raise_randomizer_execution_failed import raise_randomizer_execution_failed
# Exception
from simplibs.randomize.exceptions import RandomizeError


# Dummy randomizer function for testing
def dummy_randomizer(**kwargs):
    pass


# ---------------------------------------------------------
# 1) Test for pass-through path (RandomizeError passes directly)
# ---------------------------------------------------------

def test_raise_randomizer_execution_failed_passthrough() -> None:
    """Verifies that if original_exception is already a RandomizeError, it is re-raised directly without wrapping."""
    original_error = RandomizeError(
        error_name="CUSTOM DOMAIN ERROR",
        message="Original domain error message."
    )

    with pytest.raises(RandomizeError) as exc_info:
        raise_randomizer_execution_failed(
            value_type=int,
            randomizer=dummy_randomizer,
            kwargs={},
            original_exception=original_error,
        )

    # Ensure it's the exact same instance passed through
    assert exc_info.value is original_error


# ---------------------------------------------------------
# 2) Test for wrapping path (Unexpected exceptions get wrapped)
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "original_exception",
    [
        ValueError("Invalid value encountered inside randomizer."),
        TypeError("Unexpected type mismatch."),
        RuntimeError("Internal failure state."),
    ],
)
def test_raise_randomizer_execution_failed_wrapping(subtests, original_exception) -> None:
    """Verifies that unexpected exceptions are wrapped into a structured RandomizeError."""

    value_type = int
    kwargs = {"min_value": 0, "max_value": 100}
    rand_name = "dummy_randomizer"
    type_name = "int"

    assert_exception_function(
        subtests,
        raise_randomizer_execution_failed,

        invalid_params=(value_type, dummy_randomizer, kwargs, original_exception),
        exception_type=RandomizeError,

        error_name="RANDOMIZER_EXECUTION_FAILED",
        label="value_type",
        value=value_type,
        problem=(
            "An unexpected error occurred during randomizer execution.",
            f"Function '{rand_name}' failed to generate a value.",
        ),
        expected="Successful execution of the randomizer callable.",
        context=(
            f"Target type: {type_name}",
            f"Executed randomizer: {rand_name}()",
            f"Passed kwargs: {kwargs}",
        ),
        how_to_fix=(
            f"Check the internal logic inside '{rand_name}()'.",
            "Verify that passed keyword arguments match the function signature.",
            "Inspect the underlying intercepted exception below for details.",
        ),

        verbose=False
    )