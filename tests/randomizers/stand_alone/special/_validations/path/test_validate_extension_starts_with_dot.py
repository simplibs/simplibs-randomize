import pytest
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.stand_alone.special._validations.path import (
    validate_extension_starts_with_dot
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
        ".json",
        ".tar.gz",
        ".",
    ],
)
def test_valid_value(subtests, valid_value) -> None:
    """Test happy path for extensions starting with a dot."""

    assert_function_valid_input(
        subtests,
        validate_extension_starts_with_dot,
        valid_params=(valid_value,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "invalid_value",
    [
        "txt",
        "json",
        "tar.gz",
        "",
    ],
)
def test_invalid_value(subtests, invalid_value) -> None:
    """Test that extensions not starting with a dot raise RandomizeError."""

    assert_exception_function(
        subtests,
        validate_extension_starts_with_dot,

        invalid_params=(invalid_value,),
        exception_type=RandomizeError,

        error_name="INVALID EXTENSION FORMAT",
        label="extension",
        value=invalid_value,
        problem=f"Extension '{invalid_value}' does not start with a dot ('.').",
        expected="A string starting with a dot, such as '.txt' or '.json'.",
        how_to_fix=(
            "Add a leading dot to your extension parameter.",
            f"Example: extension='.{invalid_value}'",
        ),
        context="Validation of 'extension' format in randomize_path().",
        exception=ValueError,

        verbose=False
    )