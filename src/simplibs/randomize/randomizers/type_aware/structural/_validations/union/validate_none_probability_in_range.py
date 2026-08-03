# Outers
from ......exceptions import RandomizeError


def validate_none_probability_in_range(
    none_probability: float
) -> None:
    """Validates that none_probability is between 0.0 and 1.0."""

    if 0.0 <= none_probability <= 1.0:
        return

    raise RandomizeError(
        error_name="PARAMETER OUT OF BOUNDS",
        label="none_probability",
        value=none_probability,
        problem="The none_probability value is outside the range 0.0–1.0.",
        expected="A float between 0.0 and 1.0.",
        how_to_fix=(
            "Provide a none_probability value within the valid range.",
        ),
        context="Validation of none_probability bounds in randomize_union().",
        exception=ValueError,
    )
