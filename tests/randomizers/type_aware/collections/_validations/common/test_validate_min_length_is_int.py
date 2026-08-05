from typing import Any
# Outers
from ......exceptions import RandomizeError


EXAMPLES: dict[str, str] = {
    "randomize_dict": "randomize_dict(dict[str, int], min_length=1)",
    "randomize_list": "randomize_list(list[str], min_length=1)",
    "randomize_set": "randomize_set(set[str], min_length=1)",
    "randomize_tuple": "randomize_tuple(tuple[str, ...], min_length=1)",
}


def validate_min_length_is_int(
    min_length: Any,
    func_name: str,
) -> None:
    """Validates that min_length is an integer."""

    if type(min_length) is int:
        return

    example_code = EXAMPLES.get(func_name, f"{func_name}(min_length=1)")

    raise RandomizeError(
        error_name="INVALID PARAMETER TYPE",
        label="min_length",
        value=min_length,
        problem=f"Expected an int, but received {type(min_length).__name__}.",
        expected="A non-negative integer representing minimum length.",
        how_to_fix=(
            "Ensure you pass an integer value for min_length.",
            f"Example: {example_code}",
        ),
        context=f"Validation of 'min_length' parameter type in {func_name}().",
        exception=TypeError,
    )