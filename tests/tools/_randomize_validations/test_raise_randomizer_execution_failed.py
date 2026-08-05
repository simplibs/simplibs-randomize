import pytest

# Target
from src.simplibs.randomize.exceptions._validations.execution import (
    raise_randomizer_execution_failed
)

# Exception type
from src.simplibs.randomize.exceptions import RandomizeError

# SimpleException functional testing tool
from simplibs.exception.testing import assert_exception_function


# ---------------------------------------------------------
# 1) Passthrough větev — original_exception JE RandomizeError
# ---------------------------------------------------------

def test_raise_randomizer_execution_failed_passthrough(subtests):
    """Pokud original_exception je RandomizeError → musí se re-raisnout beze změny."""

    original = RandomizeError(message="ORIGINAL")

    # Funkce má 4 parametry → invalid_params musí obsahovat všechny
    exc = assert_exception_function(
        subtests,
        raise_randomizer_execution_failed,
        exception_type=RandomizeError,
        invalid_params=(int, lambda: None, {}, original),
        # deep_check=False → nechceme auditovat telemetry, protože se jen propouští původní výjimka
        deep_check=False,
        verbose=False,
    )

    # Ověříme, že jde o přesně tu samou instanci
    assert exc is original


# ---------------------------------------------------------
# 2) Structured error větev — original_exception NENÍ RandomizeError
# ---------------------------------------------------------

def test_raise_randomizer_execution_failed_structured(subtests):
    """Pokud original_exception není RandomizeError → musí se vytvořit strukturovaná RandomizeError."""

    value_type = int
    randomizer = lambda: 42
    kwargs = {"x": 1}
    original = ValueError("FAIL")

    rand_name = getattr(randomizer, "__name__", str(randomizer))
    type_name = getattr(value_type, "__name__", str(value_type))

    assert_exception_function(
        subtests,
        raise_randomizer_execution_failed,
        exception_type=RandomizeError,
        invalid_params=(value_type, randomizer, kwargs, original),
        # Telemetry fields expected inside the structured exception:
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
        exception=original,
        verbose=False,
        deep_check=True,
    )
