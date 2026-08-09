import pytest
from typing import Any
# Test tools
from simplibs.exception.testing import (
    assert_exception_function,
)
# Tested file
from simplibs.randomize.tools.decorator._validations import raise_param_name_is_not_str
# Exception
from simplibs.randomize.exceptions import RandomizeError


# Dummy target function for decorator tests
def dummy_func():
    pass


# ---------------------------------------------------------
# Test for negative path (raises exception directly)
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "invalid_param_name",
    [
        123,      # int
        0.5,      # float
        None,     # NoneType
        True,     # bool
        ["name"], # list
    ],
)
def test_raise_param_name_is_not_str(subtests, invalid_param_name) -> None:
    """Test that non-string parameter names passed to @value_type_name raise RandomizeError."""

    func_name = "dummy_func"

    assert_exception_function(
        subtests,
        raise_param_name_is_not_str,

        invalid_params=(invalid_param_name, dummy_func),
        exception_type=RandomizeError,

        error_name="INVALID DECORATOR PARAMETER TYPE",
        label="param_name",
        value=invalid_param_name,
        problem=f"Expected a str for @value_type_name, but received {type(invalid_param_name).__name__}.",
        expected="A string representing the parameter name.",
        how_to_fix=(
            f"Ensure you pass a string value to @value_type_name for function '{func_name}'.",
            f'Example: @value_type_name("dict_type")\ndef {func_name}(...):',
        ),
        context=f"Validation of '@value_type_name' parameter in decorator above {func_name}().",
        exception=TypeError,

        verbose=False
    )