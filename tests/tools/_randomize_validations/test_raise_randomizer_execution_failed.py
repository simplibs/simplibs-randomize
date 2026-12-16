from typing import Any

import pytest
from simplibs.exception.testing import assert_exception_function
from simplibs.randomize.exceptions import RandomizeError
from simplibs.randomize.tools._randomize_validations.raise_randomizer_execution_failed import raise_randomizer_execution_failed


def dummy_randomizer(*, min_value: int = 0, max_value: int = 100) -> int:
    return min_value


def test_a_randomize_error_passes_through_unchanged() -> None:
    original_error = RandomizeError(error_name="RANDOMIZE_PARAM_TYPE_ERROR", message="Original domain error message.")

    with pytest.raises(RandomizeError) as caught:
        raise_randomizer_execution_failed(int, dummy_randomizer, {}, original_error)

    assert caught.value is original_error


@pytest.mark.parametrize(
    "original_exception",
    [ValueError("Invalid value."), TypeError("Type mismatch."), RuntimeError("Internal failure."), KeyError("key")],
    ids=["value-error", "type-error", "runtime-error", "key-error"],
)
def test_raise_randomizer_execution_failed_contract(subtests: Any, original_exception: Exception) -> None:
    kwargs = {"min_value": 0, "max_value": 100}

    exc = assert_exception_function(
        subtests,
        raise_randomizer_execution_failed,
        invalid_params=(int, dummy_randomizer, kwargs, original_exception),
        exception_type=RandomizeError,
        error_name="RANDOMIZE_RESOLVE_EXECUTION_FAILED_ERROR",
        label="value_type",
        value=int,
        problem=(
            "An unexpected error occurred during randomizer execution.",
            "Function 'dummy_randomizer' failed to generate a value.",
        ),
        expected="Successful execution of the randomizer callable.",
        context=(
            "Target type: int",
            "Executed randomizer: dummy_randomizer()",
            f"Passed kwargs: {kwargs}",
            "Accepted signature: dummy_randomizer(*, min_value: int = 0, max_value: int = 100) -> int",
        ),
        how_to_fix=(
            "Verify that passed keyword arguments match the function signature.",
            "Check the internal logic inside 'dummy_randomizer()'.",
            "Inspect the underlying intercepted exception below for details.",
        ),
        exception=original_exception,
        verbose=False,
    )

    assert exc is not None


def test_a_value_without_a_name_is_described_by_its_text() -> None:
    with pytest.raises(RandomizeError) as caught:
        raise_randomizer_execution_failed(5, dummy_randomizer, {}, ValueError("boom"))

    assert "Target type: 5" in str(caught.value)
