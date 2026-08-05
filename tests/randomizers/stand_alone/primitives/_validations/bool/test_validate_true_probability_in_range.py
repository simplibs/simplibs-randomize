# Outers
from .....exceptions import RandomizeError


def validate_true_probability_in_range(
    true_probability: float
) -> None:
    """Validates that true_probability is within the [0.0, 1.0] interval."""

    if 0.0 <= true_probability <= 1.0:
        return

    raise RandomizeError(
        error_name="PARAMETER OUT OF BOUNDS",
        label="true_probability",
        value=true_probability,
        problem=f"Probability value {true_probability} is outside the allowed range [0.0, 1.0].",
        expected="A float value in the range 0.0 <= true_probability <= 1.0.",
        how_to_fix=(
            "Provide a probability float between 0.0 (never True) and 1.0 (always True).",
            "If you are passing percentages (e.g., 50), divide by 100.0 first (e.g., 0.5).",
        ),
        context="Validation of 'true_probability' parameter boundaries in randomize_bool().",
        exception=ValueError,
    )