import pytest
from pathlib import Path
from typing import Any
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.stand_alone.special._validations.path import (
    validate_directory_is_str_or_path
)
# Exception
from simplibs.randomize.exceptions import RandomizeError


# ---------------------------------------------------------
# 1) Test for happy path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "valid_value",
    [
        "/tmp",
        "relative/path",
        Path("/tmp"),
        Path("."),
    ],
)
def test_valid_value(subtests, valid_value) -> None:
    """Test happy path for valid string or Path directory values."""

    assert_function_valid_input(
        subtests,
        validate_directory_is_str_or_path,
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
        ["/tmp"],  # list
    ],
)
def test_invalid_value(subtests, invalid_value) -> None:
    """Test that non-string/Path directory values raise RandomizeError."""

    assert_exception_function(
        subtests,
        validate_directory_is_str_or_path,

        invalid_params=(invalid_value,),
        exception_type=RandomizeError,

        error_name="INVALID PARAMETER TYPE",
        label="directory",
        value=invalid_value,
        problem=f"Expected str or Path, but received {type(invalid_value).__name__}.",
        expected="A valid directory path as a string or Path instance.",
        how_to_fix=(
            "Ensure you pass a string or Path instance for directory.",
            "Example: randomize_path(directory='/tmp')",
        ),
        context="Validation of 'directory' parameter type in randomize_path().",
        exception=TypeError,

        verbose=False
    )