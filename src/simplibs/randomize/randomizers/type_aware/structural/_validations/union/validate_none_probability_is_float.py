from typing import Any
# Outers
from ......exceptions import RandomizeError


def validate_none_probability_is_float(
    none_probability: Any
) -> None:
    """Validates that none_probability is a float."""

    if type(none_probability) is float:
        return

    raise RandomizeError(
        error_name="INVALID PARAMETER TYPE",
        label="none_probability",
        value=none_probability,
        problem=f"Expected a float, but received {type(none_probability).__name__}.",
        expected="A float between 0.0 and 1.0.",
        how_to_fix=(
            "Ensure you pass a float value for none_probability.",
            "Example: randomize_union(int | None, none_probability=0.3)",
        ),
        context="Validation of none_probability type in randomize_union().",
        exception=TypeError,
    )
