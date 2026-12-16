from typing import Any
# Outers
from .....exceptions import RandomizeError


def validate_value_is_not_callable(
    key: Any,
    value: Any,
) -> None:
    """Raises an exception indicating that the value assigned to a key must be callable (a function or callable class)."""

    if not callable(value):

        raise RandomizeError(
            error_name="RANDOMIZE_REGISTRY_INVALID_RANDOMIZER_ERROR",
            label="value",
            value=value,
            problem=f"The randomizer value for key '{key}' must be callable, but received {type(value).__name__}.",
            expected="A callable object (a function, lambda, or class with a __call__ method).",
            how_to_fix=(
                f"Ensure the value passed for key '{key}' is a callable function, not a result or static value.",
                "Example: user_randomizers.add(int, lambda: 42)  # Pass the function, not the executed value",
            ),
            context="Validation of randomizer value registration in RandomizerBase.",
            exception=TypeError,
        )


_DESIGN_NOTES = """
# validate_value_is_not_callable Exception Helper

## Conceptual Overview
- Type: Conditional Validation Utility.
- Purpose: Enforces that any value registered against a type key in `RandomizerBase` is a valid callable generator.
- Role in Architecture: Guards the registry insertion pipeline against non-callable static values or results that would crash resolution at runtime.

## Execution Flow & Architecture

1. **Callable Check:** Evaluates whether the incoming `value` is callable via built-in `callable()`.
2. **Structured Raising:** If not callable, instantiates and raises a comprehensive `RandomizeError` wrapping a `TypeError` with explicit guidance on passing callables instead of static values.
"""