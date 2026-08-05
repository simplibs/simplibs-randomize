# Outers
from ......exceptions import RandomizeError


EXAMPLES: dict[str, str] = {
    "randomize_dict": "randomize_dict(dict[str, int], max_length=5)",
    "randomize_list": "randomize_list(list[str], max_length=5)",
    "randomize_set": "randomize_set(set[str], max_length=5)",
    "randomize_tuple": "randomize_tuple(tuple[str, ...], max_length=5)",
}


def validate_max_length_is_non_negative(
    max_length: int,
    func_name: str,
) -> None:
    """Validates that max_length is non-negative (>= 0)."""

    if max_length >= 0:
        return

    example_code = EXAMPLES.get(func_name, f"{func_name}(max_length=5)")

    raise RandomizeError(
        error_name="PARAMETER OUT OF BOUNDS",
        label="max_length",
        value=max_length,
        problem=f"The max_length value {max_length} cannot be negative.",
        expected="An integer greater than or equal to 0.",
        how_to_fix=(
            "Provide a max_length value that is 0 or greater.",
            f"Example: {example_code}",
        ),
        context=f"Validation of 'max_length' parameter bounds in {func_name}().",
        exception=ValueError,
    )


_DESIGN_NOTES = """
# validate_max_length_is_non_negative Exception Helper

## Conceptual Overview
- Type: Conditional Range Validation Utility (Shared).
- Purpose: Enforces that `max_length` is non-negative (`>= 0`) across collection randomizers.
- Role in Architecture: Guards collection length configurations against negative maximum length bounds using context-aware dynamic code examples.

## Execution Flow & Architecture

1. **Range Check:** Verifies if `max_length >= 0`. Returns silently if valid.
2. **Contextual Example Lookup:** Resolves a matching usage example based on the calling function name from the `EXAMPLES` dictionary.
3. **Structured Raising:** If negative, raises a `RandomizeError` wrapping a `ValueError` with clear correction steps and code examples.
"""