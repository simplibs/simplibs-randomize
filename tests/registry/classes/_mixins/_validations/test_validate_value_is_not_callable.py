import pytest
from typing import Any
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.registry.classes._mixins._validations.validate_value_is_not_callable import validate_value_is_not_callable
# Exception
from simplibs.randomize.exceptions import RandomizeError


# Dummy callable class for testing happy path
class CallableClass:
    def __call__(self):
        return 1


# ---------------------------------------------------------
# 1) Test for happy path (Callable values pass silently)
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "valid_value",
    [
        lambda: 42,
        print,
        CallableClass(),
    ],
)
def test_valid_callable_value(subtests, valid_value) -> None:
    """Test happy path for valid callable randomizer values."""

    assert_function_valid_input(
        subtests,
        validate_value_is_not_callable,
        valid_params=(int, valid_value),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path (Non-callable values raise RandomizeError)
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "invalid_value",
    [
        42,                 # int
        "not_a_callable",   # str
        None,               # NoneType
        [1, 2, 3],          # list
    ],
)
def test_invalid_non_callable_value(subtests, invalid_value) -> None:
    """Test that passing non-callable values as randomizers raises RandomizeError."""

    key = int

    assert_exception_function(
        subtests,
        validate_value_is_not_callable,

        invalid_params=(key, invalid_value),
        exception_type=RandomizeError,

        error_name="INVALID RANDOMIZER TYPE",
        label="value",
        value=invalid_value,
        problem=f"The randomizer value for key '{key}' must be callable, but received {type(invalid_value).__name__}.",
        expected="A callable object (a function, lambda, or class with a __call__ method).",
        how_to_fix=(
            f"Ensure the value passed for key '{key}' is a callable function, not a result or static value.",
            "Example: user_randomizers.add(int, lambda: 42)  # Pass the function, not the executed value",
        ),
        context="Validation of randomizer value registration in RandomizerBase.",
        exception=TypeError,

        verbose=False
    )