import pytest

# Target
from src.simplibs.randomize.exceptions._validations.value import (
    validate_value_is_not_callable
)

# Exception type
from src.simplibs.randomize.exceptions import RandomizeError

# SimpleException functional testing tool
from simplibs.exception.testing import assert_exception_function


def test_validate_value_is_not_callable(subtests):
    """Comprehensive functional audit of the structured RandomizeError."""

    key = "my_key"
    bad_value = 123  # not callable → triggers the error
    value_type_name = type(bad_value).__name__

    assert_exception_function(
        subtests,
        validate_value_is_not_callable,
        exception_type=RandomizeError,
        invalid_params=(key, bad_value),
        # Telemetry fields expected inside the exception:
        error_name="INVALID RANDOMIZER TYPE",
        label="value",
        value=bad_value,
        problem=f"The randomizer value for key '{key}' must be callable, but received {value_type_name}.",
        expected="A callable object (a function, lambda, or class with a __call__ method).",
        how_to_fix=(
            f"Ensure the value passed for key '{key}' is a callable function, not a result or static value.",
            "Example: user_randomizers.add(int, lambda: 42)  # Pass the function, not the executed value",
        ),
        context="Validation of randomizer value registration in RandomizerBase.",
        exception=TypeError,
        verbose=False,
        deep_check=True,
    )
