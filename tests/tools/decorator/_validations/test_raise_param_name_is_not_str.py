import pytest
from typing import Any, Callable
# Test tools
from simplibs.exception.testing import assert_exception_function
# Tested file
from simplibs.randomize.tools.decorator._validations import (
    raise_param_name_is_not_str
)
# Exception
from simplibs.randomize.exceptions import RandomizeError


# Helper function for testing
def dummy_func(*args: Any, **kwargs: Any) -> Any:
    pass


# ---------------------------------------------------------
# Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "param_name, param_type_name",
    [
        (123, "int"),
        (None, "NoneType"),
        (True, "bool"),
        (["name"], "list"),
    ],
)
def test_raise_param_name_is_not_str(subtests, param_name, param_type_name) -> None:
    """Test that passing a non-string param_name raises RandomizeError with expected attributes."""

    func_name = getattr(dummy_func, "__name__", str(dummy_func))

    assert_exception_function(
        subtests,
        raise_param_name_is_not_str,

        invalid_params=(param_name, dummy_func),
        exception_type=RandomizeError,

        error_name="INVALID DECORATOR PARAMETER TYPE",
        label="param_name",
        value=param_name,
        problem=f"Expected a str for @value_type_name, but received {param_type_name}.",
        expected="A string representing the parameter name.",
        how_to_fix=(
            f"Ensure you pass a string value to @value_type_name for function '{func_name}'.",
            f"Example: @value_type_name(\"dict_type\")\ndef {func_name}(...):",
        ),
        context=f"Validation of '@value_type_name' parameter in decorator above {func_name}().",
        exception=TypeError,

        verbose=False
    )