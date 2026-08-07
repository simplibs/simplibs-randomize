import pytest
from typing import Any, Literal, Dict, List
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.type_aware.structural._validations.literal import (
    validate_literal_type_is_literal
)
# Exception
from simplibs.randomize.exceptions import RandomizeError


# ---------------------------------------------------------
# 1) Test for happy path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "literal_type",
    [
        Literal[1],
        Literal["A", "B"],
        Literal[True, False, None],
        Literal,
    ],
)
def test_valid_values(subtests, literal_type) -> None:
    """Test happy path when literal_type is a Literal type."""

    assert_function_valid_input(
        subtests,
        validate_literal_type_is_literal,
        valid_params=(literal_type,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "literal_type",
    [
        int,
        str,
        list[str],
        Dict[str, int],
        123,
    ],
)
def test_invalid_values(subtests, literal_type) -> None:
    """Test that non-Literal types raise RandomizeError."""

    assert_exception_function(
        subtests,
        validate_literal_type_is_literal,

        invalid_params=(literal_type,),
        exception_type=RandomizeError,

        error_name="INVALID TARGET TYPE",
        label="literal_type",
        value=literal_type,
        problem="The literal_type is not a Literal type.",
        expected="A Literal type such as Literal[1, 2, 3].",
        how_to_fix=(
            "Ensure that you pass a Literal type.",
            "Example: randomize_literal(Literal['A', 'B'])",
        ),
        context="Validation of literal_type origin in randomize_literal().",
        exception=TypeError,

        verbose=False
    )