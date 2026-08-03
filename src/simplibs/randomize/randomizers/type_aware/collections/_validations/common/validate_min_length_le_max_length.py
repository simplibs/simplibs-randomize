# Outers
from ......exceptions import RandomizeError


EXAMPLES: dict[str, str] = {
    "randomize_dict": "randomize_dict(dict[str, int], min_length=1, max_length=5)",
    "randomize_list": "randomize_list(list[str], min_length=1, max_length=5)",
    "randomize_set": "randomize_set(set[str], min_length=1, max_length=5)",
    "randomize_tuple": "randomize_tuple(tuple[str, ...], min_length=1, max_length=5)",
}


def validate_min_length_le_max_length(
    min_length: int,
    max_length: int,
    func_name: str,
) -> None:
    """Validates that min_length is less than or equal to max_length."""

    if min_length <= max_length:
        return

    example_code = EXAMPLES.get(func_name, f"{func_name}(min_length=1, max_length=5)")

    raise RandomizeError(
        error_name="INVALID RANGE",
        label="min_length vs max_length",
        value=(min_length, max_length),
        problem=f"min_length ({min_length}) is greater than max_length ({max_length}).",
        expected="min_length must be less than or equal to max_length.",
        how_to_fix=(
            "Ensure min_length <= max_length.",
            f"Example: {example_code}",
        ),
        context=f"Validation of length range in {func_name}().",
        exception=ValueError,
    )