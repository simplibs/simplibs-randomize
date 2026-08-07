import pytest
from typing import Any, Literal
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.type_aware.structural._validations.literal import (
    validate_literal_type_has_values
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
    ],
)
def test_valid_values(subtests, literal_type) -> None:
    """Test happy path when literal_type defines at least one value."""

    assert_function_valid_input(
        subtests,
        validate_literal_type_has_values,
        valid_params=(literal_type,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "literal_type",
    [
        Literal,
    ],
)
def test_invalid_values(subtests, literal_type) -> None:
    """Test that empty literal_type raises RandomizeError."""

    assert_exception_function(
        subtests,
        validate_literal_type_has_values,

        invalid_params=(literal_type,),
        exception_type=RandomizeError,

        error_name="EMPTY LITERAL",
        label="literal_type",
        value=literal_type,
        problem="The literal_type does not define any values.",
        expected="A Literal with at least one value.",
        how_to_fix=(
            "Provide a Literal type with one or more values.",
            "Example: Literal[1]",
            "Example: Literal['A', 'B']",
        ),
        context="Validation of literal_type value count in randomize_literal().",
        exception=ValueError,

        verbose=False
    )