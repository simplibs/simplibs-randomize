import pytest
from typing import Any
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.stand_alone.special._validations.path import (
    validate_extension_is_str
)
# Exception
from simplibs.randomize.exceptions import RandomizeError


# ---------------------------------------------------------
# 1) Test for happy path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "valid_value",
    [
        ".txt",
        "json",
        "",
        ".tar.gz",
    ],
)
def test_valid_value(subtests, valid_value) -> None:
    """Test happy path for valid string extension values."""

    assert_function_valid_input(
        subtests,
        validate_extension_is_str,
        valid_params=(valid_value,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "invalid_value",
    [
        123,       # int
        None,      # NoneType
        True,      # bool
        [".txt"],  # list
    ],
)
def test_invalid_value(subtests, invalid_value) -> None:
    """Test that non-string extension values raise RandomizeError."""

    assert_exception_function(
        subtests,
        validate_extension_is_str,

        invalid_params=(invalid_value,),
        exception_type=RandomizeError,

        error_name="INVALID PARAMETER TYPE",
        label="extension",
        value=invalid_value,
        problem=f"Expected str, but received {type(invalid_value).__name__}.",
        expected="A string representing a file extension (e.g., '.txt').",
        how_to_fix=(
            "Ensure you pass a string for extension.",
            "Example: randomize_path(extension='.txt')",
        ),
        context="Validation of 'extension' parameter type in randomize_path().",
        exception=TypeError,

        verbose=False
    )