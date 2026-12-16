from typing import Any

import pytest
from simplibs.exception.testing import assert_exception_function
from simplibs.randomize.exceptions import RandomizeError
from simplibs.randomize.randomizers.stand_alone.primitives._validations.bool import validate_true_probability_is_numeric


@pytest.mark.parametrize(
    "true_probability",
    ["0.5", None, True, False, [0.5], 1 + 0j],
    ids=["str", "none", "true", "false", "list", "complex"],
)
def test_validate_true_probability_is_numeric_contract(subtests: Any, true_probability: Any) -> None:
    exc = assert_exception_function(
        subtests,
        validate_true_probability_is_numeric,
        invalid_params=(true_probability,),
        valid_params=(0.5,),
        exception_type=RandomizeError,
        error_name="RANDOMIZE_PARAM_TYPE_ERROR",
        label="true_probability",
        value=true_probability,
        problem=f"Expected a float or an int, but received {type(true_probability).__name__}.",
        expected="A number between 0 and 1 (e.g., 0.5, 0.8, 0 or 1).",
        how_to_fix=(
            "Ensure you pass a number for the probability constraint.",
            "Example: randomize_bool(true_probability=0.75)",
        ),
        context="Validation of 'true_probability' parameter type in randomize_bool().",
        exception=TypeError,
        verbose=False,
    )

    assert isinstance(exc, TypeError)


@pytest.mark.parametrize("true_probability", [0, 1, 0.0, 0.5, 0.75, 1.0], ids=["int-0", "int-1", "0.0", "0.5", "0.75", "1.0"])
def test_a_float_or_an_int_is_accepted(true_probability: float) -> None:
    validate_true_probability_is_numeric(true_probability)
