from typing import Any, Callable, NoReturn
# Outers
from ....exceptions import RandomizeError


def raise_param_name_is_not_str(
    param_name: Any,
    func: Callable[..., Any],
) -> NoReturn:
    """Raises an exception indicating that param_name passed to the decorator is not of type str."""

    func_name = getattr(func, "__name__", str(func))

    raise RandomizeError(
        error_name="RANDOMIZE_DECORATOR_PARAM_ERROR",
        label="param_name",
        value=param_name,
        problem=f"Expected a str for @value_type_name, but received {type(param_name).__name__}.",
        expected="A string representing the parameter name.",
        how_to_fix=(
            f"Ensure you pass a string value to @value_type_name for function '{func_name}'.",
            f"Example: @value_type_name(\"dict_type\")\ndef {func_name}(...):",
        ),
        context=f"Validation of '@value_type_name' parameter in decorator above {func_name}().",
        exception=TypeError,
    )


_DESIGN_NOTES = """
# raise_param_name_is_not_str Exception Helper

## Conceptual Overview
- Type: Exception Raising Utility.
- Purpose: Validates that the parameter name passed to the `@value_type_name` decorator factory is a valid string.
- Role in Architecture: Guards metadata attachment against invalid non-string identifiers that would break subsequent attribute matching.

## Execution Flow & Architecture

1. **Target Identification:** Safely extracts the name of the decorated function target.
2. **Structured Raising:** Instantiates and raises a comprehensive `RandomizeError` wrapping a `TypeError` with explicit instructions on proper decorator usage.
"""