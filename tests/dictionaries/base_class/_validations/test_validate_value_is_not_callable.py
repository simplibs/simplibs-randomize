import pytest
from typing import Any
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.dictionaries.base_class._validations import (
    validate_value_is_not_callable
)
# Exception
from simplibs.randomize.exceptions import RandomizeError


# Helper callable objects
def dummy_func():
    pass

class DummyCallableClass:
    def __call__(self):
        pass

dummy_callable_obj = DummyCallableClass()


# ---------------------------------------------------------
# 1) Test for happy path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "key, value",
    [
        (int, dummy_func),
        (str, lambda: "test"),
        (float, dummy_callable_obj),
    ],
)
def test_valid_values(subtests, key, value) -> None:
    """Test happy path when value is callable."""

    assert_function_valid_input(
        subtests,
        validate_value_is_not_callable,
        valid_params=(key, value),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "key, value",
    [
        (int, 42),
        (str, "not_callable"),
        (float, None),
    ],
)
def test_invalid_values(subtests, key, value) -> None:
    """Test that non-callable values raise RandomizeError."""

    assert_exception_function(
        subtests,
        validate_value_is_not_callable,

        invalid_params=(key, value),
        exception_type=RandomizeError,

        error_name="INVALID RANDOMIZER TYPE",
        label="value",
        value=value,
        problem=f"The randomizer value for key '{key}' must be callable, but received {type(value).__name__}.",
        expected="A callable object (a function, lambda, or class with a __call__ method).",
        how_to_fix=(
            f"Ensure the value passed for key '{key}' is a callable function, not a result or static value.",
            "Example: user_randomizers.add(int, lambda: 42)  # Pass the function, not the executed value",
        ),
        context="Validation of randomizer value registration in RandomizerBase.",
        exception=TypeError,

        verbose=False
    )