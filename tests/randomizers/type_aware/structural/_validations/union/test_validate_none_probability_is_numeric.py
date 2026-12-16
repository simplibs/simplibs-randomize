from typing import Any

import pytest
from simplibs.exception.testing import assert_exception_function
from simplibs.randomize.exceptions import RandomizeError
from simplibs.randomize.randomizers.type_aware.structural._validations.union import validate_none_probability_is_numeric


@pytest.mark.parametrize(
    "none_probability",
    ["0.5", None, True, False, [0.5], 1 + 0j],
    ids=["str", "none", "true", "false", "list", "complex"],
)
def test_validate_none_probability_is_numeric_contract(subtests: Any, none_probability: Any) -> None:
    exc = assert_exception_function(
        subtests,
        validate_none_probability_is_numeric,
        invalid_params=(none_probability,),
        valid_params=(0.3,),
        exception_type=RandomizeError,
        error_name="RANDOMIZE_PARAM_TYPE_ERROR",
        label="none_probability",
        value=none_probability,
        problem=f"Expected a float or an int, but received {type(none_probability).__name__}.",
        expected="A number between 0 and 1.",
        how_to_fix=(
            "Ensure you pass a number for none_probability.",
            "Example: randomize_union(int | None, none_probability=0.3)",
        ),
        context="Validation of none_probability type in randomize_union().",
        exception=TypeError,
        verbose=False,
    )

    assert isinstance(exc, TypeError)


@pytest.mark.parametrize("none_probability", [0, 1, 0.0, 0.3, 1.0], ids=["int-0", "int-1", "0.0", "0.3", "1.0"])
def test_a_float_or_an_int_is_accepted(none_probability: float) -> None:
    validate_none_probability_is_numeric(none_probability)
