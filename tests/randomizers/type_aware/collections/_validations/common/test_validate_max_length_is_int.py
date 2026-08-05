from typing import Any
# Outers
from ......exceptions import RandomizeError


EXAMPLES: dict[str, str] = {
    "randomize_dict": "randomize_dict(dict[str, int], max_length=5)",
    "randomize_list": "randomize_list(list[str], max_length=5)",
    "randomize_set": "randomize_set(set[str], max_length=5)",
    "randomize_tuple": "randomize_tuple(tuple[str, ...], max_length=5)",
}


def validate_max_length_is_int(
    max_length: Any,
    func_name: str,
) -> None:
    """Validates that max_length is an integer."""

    if type(max_length) is int:
        return

    example_code = EXAMPLES.get(func_name, f"{func_name}(max_length=5)")

    raise RandomizeError(
        error_name="INVALID PARAMETER TYPE",
        label="max_length",
        value=max_length,
        problem=f"Expected an int, but received {type(max_length).__name__}.",
        expected="A non-negative integer representing maximum length.",
        how_to_fix=(
            "Ensure you pass an integer value for max_length.",
            f"Example: {example_code}",
        ),
        context=f"Validation of 'max_length' parameter type in {func_name}().",
        exception=TypeError,
    )