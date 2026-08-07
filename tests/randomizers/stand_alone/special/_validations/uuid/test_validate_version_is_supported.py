import pytest
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.stand_alone.special._validations.uuid import (
    validate_version_is_supported,
    SUPPORTED_UUID_VERSIONS,
)
# Exception
from simplibs.randomize.exceptions import RandomizeError


# ---------------------------------------------------------
# 1) Test for happy path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "valid_value",
    list(SUPPORTED_UUID_VERSIONS),
)
def test_valid_value(subtests, valid_value) -> None:
    """Test happy path for supported UUID versions."""

    assert_function_valid_input(
        subtests,
        validate_version_is_supported,
        valid_params=(valid_value,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "invalid_value",
    [
        1,
        2,
        3,
        5,
        0,
        -4,
    ],
)
def test_invalid_value(subtests, invalid_value) -> None:
    """Test that unsupported UUID versions raise RandomizeError."""
    # Ensure our test invalid values are actually not in SUPPORTED_UUID_VERSIONS
    if invalid_value in SUPPORTED_UUID_VERSIONS:
        return

    supported_str = ", ".join(map(str, SUPPORTED_UUID_VERSIONS))

    assert_exception_function(
        subtests,
        validate_version_is_supported,

        invalid_params=(invalid_value,),
        exception_type=RandomizeError,

        error_name="UNSUPPORTED UUID VERSION",
        label="version",
        value=invalid_value,
        problem=f"UUID version {invalid_value} is not supported.",
        expected=f"A supported UUID version integer (currently: {supported_str}).",
        how_to_fix=(
            f"Pass a supported UUID version (e.g., version=4).",
        ),
        context="Validation of 'version' value in randomize_uuid().",
        exception=ValueError,

        verbose=False
    )