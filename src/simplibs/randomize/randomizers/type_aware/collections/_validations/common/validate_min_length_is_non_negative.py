# Outers
from ......exceptions import RandomizeError


EXAMPLES: dict[str, str] = {
    "randomize_dict": "randomize_dict(dict[str, int], min_length=0)",
    "randomize_list": "randomize_list(list[str], min_length=0)",
    "randomize_set": "randomize_set(set[str], min_length=0)",
    "randomize_tuple": "randomize_tuple(tuple[str, ...], min_length=0)",
}


def validate_min_length_is_non_negative(
    min_length: int,
    func_name: str,
) -> None:
    """Validates that min_length is non-negative (>= 0)."""

    if min_length >= 0:
        return

    example_code = EXAMPLES.get(func_name, f"{func_name}(min_length=0)")

    raise RandomizeError(
        error_name="PARAMETER OUT OF BOUNDS",
        label="min_length",
        value=min_length,
        problem=f"The min_length value {min_length} cannot be negative.",
        expected="An integer greater than or equal to 0.",
        how_to_fix=(
            "Provide a min_length value that is 0 or greater.",
            f"Example: {example_code}",
        ),
        context=f"Validation of 'min_length' parameter bounds in {func_name}().",
        exception=ValueError,
    )


_DESIGN_NOTES = """
# validate_min_length_is_non_negative Exception Helper

## Conceptual Overview
- Type: Conditional Range Validation Utility (Shared).
- Purpose: Enforces that `min_length` is non-negative (`>= 0`) across collection randomizers.
- Role in Architecture: Guards collection length configurations against negative minimum length bounds using context-aware dynamic code examples.

## Execution Flow & Architecture

1. **Range Check:** Verifies if `min_length >= 0`. Returns silently if valid.
2. **Contextual Example Lookup:** Resolves a matching usage example based on the calling function name from the `EXAMPLES` dictionary.
3. **Structured Raising:** If negative, raises a `RandomizeError` wrapping a `ValueError` with clear correction steps and code examples.
"""