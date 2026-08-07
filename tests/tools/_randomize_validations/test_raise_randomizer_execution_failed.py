import pytest
from typing import Any, Callable
# Test tools
from simplibs.exception.testing import assert_exception_function
# Tested file
from simplibs.randomize.randomizers.type_aware.structural._validations.registry.raise_randomizer_execution_failed import raise_randomizer_execution_failed
# Exception
from simplibs.randomize.exceptions import RandomizeError


# Helper randomizers and exceptions for testing
def dummy_randomizer(**kwargs) -> Any:
    pass

origin_error = ValueError("Something went wrong internally")
domain_error = RandomizeError(
    error_name="DOMAIN_ERROR",
    exception=ValueError("Inner"),
    label="test",
    value=1,
    problem="Problem",
    expected="Expected",
    how_to_fix=("Fix",),
    context=("Context",),
)


# ---------------------------------------------------------
# Test for exception path (wrapping standard Exception)
# ---------------------------------------------------------

def test_raise_randomizer_execution_failed_wraps_exception(subtests) -> None:
    """Test that unexpected exceptions are wrapped in a RandomizeError."""

    rand_name = getattr(dummy_randomizer, "__name__", str(dummy_randomizer))
    type_name = getattr(int, "__name__", str(int))
    kwargs = {"min_value": 0}

    assert_exception_function(
        subtests,
        raise_randomizer_execution_failed,

        invalid_params=(int, dummy_randomizer, kwargs, origin_error),
        exception_type=RandomizeError,

        error_name="RANDOMIZER_EXECUTION_FAILED",
        exception=origin_error,
        label="value_type",
        value=int,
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


# ---------------------------------------------------------
# Test for pass-through path (when original_exception is already RandomizeError)
# ---------------------------------------------------------

def test_raise_randomizer_execution_failed_passes_through_domain_error() -> None:
    """Test that RandomizeError is re-raised directly without wrapping."""

    with pytest.raises(RandomizeError) as exc_info:
        raise_randomizer_execution_failed(
            value_type=int,
            randomizer=dummy_randomizer,
            kwargs={},
            original_exception=domain_error,
        )

    # Verify it's the exact same instance passed through
    assert exc_info.value is domain_error