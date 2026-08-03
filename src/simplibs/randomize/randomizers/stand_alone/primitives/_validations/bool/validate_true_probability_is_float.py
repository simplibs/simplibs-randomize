from typing import Any
# Outers
from .....exceptions import RandomizeError


def validate_true_probability_is_float(
    true_probability: Any
) -> None:
    """Validates that true_probability is a float."""

    if type(true_probability) is float:
        return

    raise RandomizeError(
        error_name="INVALID PARAMETER TYPE",
        label="true_probability",
        value=true_probability,
        problem=f"Expected a float, but received {type(true_probability).__name__}.",
        expected="A float value between 0.0 and 1.0 (e.g., 0.5 or 0.8).",
        how_to_fix=(
            "Ensure you pass a floating-point number for the probability constraint.",
            "Example: randomize_bool(true_probability=0.75)",
        ),
        context="Validation of 'true_probability' parameter type in randomize_bool().",
        exception=TypeError,
    )