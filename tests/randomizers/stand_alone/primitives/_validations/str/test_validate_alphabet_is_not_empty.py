import pytest
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.stand_alone.primitives._validations.str import (
    validate_alphabet_is_not_empty
)
# Exception
from simplibs.randomize.exceptions import RandomizeError


# ---------------------------------------------------------
# 1) Test for happy path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "valid_value",
    [
        "a",
        "abc",
        "0123456789",
        " ",
    ],
)
def test_valid_value(subtests, valid_value) -> None:
    """Test happy path for non-empty alphabet strings."""

    assert_function_valid_input(
        subtests,
        validate_alphabet_is_not_empty,
        valid_params=(valid_value,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "invalid_value",
    [
        "",
    ],
)
def test_invalid_value(subtests, invalid_value) -> None:
    """Test that empty alphabet string raises RandomizeError."""

    assert_exception_function(
        subtests,
        validate_alphabet_is_not_empty,

        invalid_params=(invalid_value,),
        exception_type=RandomizeError,

        error_name="EMPTY ALPHABET",
        label="alphabet",
        value=invalid_value,
        problem="The alphabet string cannot be empty.",
        expected="A string containing at least one character.",
        how_to_fix=(
            "Provide a non-empty string of allowed characters for alphabet.",
            "Example: alphabet=string.ascii_letters",
        ),
        context="Validation of 'alphabet' content in randomize_str().",
        exception=ValueError,

        verbose=False
    )