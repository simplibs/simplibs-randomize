from typing import Any
# Outers
from ....exceptions import RandomizeError


def validate_value_is_not_callable(
    key: Any,
    value: Any,
) -> None:
    """Vyvolá výjimku oznamující, že hodnota přiřazovaná ke klíči musí být callable (funkce nebo volatelná třída)."""

    if not callable(value):

        raise RandomizeError(
            error_name="INVALID RANDOMIZER TYPE",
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