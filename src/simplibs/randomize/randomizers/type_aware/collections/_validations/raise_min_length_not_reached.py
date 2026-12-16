from typing import Any, NoReturn
# Outers
from .....exceptions import RandomizeError


def raise_min_length_not_reached(
    type_name: str,
    value_type: Any,
    min_length: int,
    reached_length: int,
    max_attempts: int,
) -> NoReturn:
    """Raises an exception indicating that too few unique items could be generated to satisfy min_length."""

    func_name = f"randomize_{type_name}"

    raise RandomizeError(
        error_name="RANDOMIZE_COLLECTION_MIN_LENGTH_ERROR",
        label="min_length",
        value=min_length,
        problem=(
            f"Only {reached_length} unique item(s) could be generated, but min_length is {min_length}.",
            f"Generation stopped after more than {max_attempts} consecutive duplicate draws.",
        ),
        expected=f"A min_length that the item type of {value_type!r} can satisfy with unique values.",
        how_to_fix=(
            "Lower min_length.",
            "Or use an item type with more distinct values (e.g. int instead of bool).",
            f"Or raise max_attempts if the type has enough values but they repeat often: {func_name}(..., max_attempts=500)",
        ),
        context=f"Unique item generation in {func_name}().",
        exception=ValueError,
    )


_DESIGN_NOTES = """
# raise_min_length_not_reached Exception Helper

## Conceptual Overview
- Type: Structured Exception Raising Utility.
- Purpose: Signals that `randomize_set` or `randomize_dict` could not reach `min_length` unique items.
- Role in Architecture: Shared by both consumers, therefore it lives at the root of the collections validations package.

## Design & Implementation Details
- Return type is `NoReturn`, so type checkers know the code after the call is unreachable.
- Raised only when the result is below `min_length`. A result between `min_length` and the drawn target length is
  valid (it respects the requested bounds) and is returned as it is.
- `type_name` (`"set"` or `"dict"`) names the calling function in the message.
"""
