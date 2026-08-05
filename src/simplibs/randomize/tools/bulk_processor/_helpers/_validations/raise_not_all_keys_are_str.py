from collections.abc import Mapping
from typing import Any
# Outers
from .....exceptions import RandomizeError


def raise_not_all_keys_are_str(
    item: Any,
) -> None:
    """Raises an exception indicating that not all keys in the kwargs mapping are of type str.

    Args:
        item: The original input specification tuple in the form (value_type, kwargs_mapping).
    """
    # 1. Extract invalid keys for an exact diagnostic printout in the error message
    invalid_keys = []
    if isinstance(item, tuple) and len(item) == 2 and isinstance(item[1], Mapping):
        invalid_keys = [
            f"'{k}' ({type(k).__name__})"
            for k in item[1].keys()
            if not isinstance(k, str)
        ]

    invalid_keys_str = ", ".join(invalid_keys) if invalid_keys else "unknown non-string keys"

    # 2. Raise a structured exception
    raise RandomizeError(
        error_name="INVALID KWARGS KEY TYPE IN BULK SPECIFICATION",
        label="item",
        value=item,
        problem=(
            f"Keyword argument dictionary contains non-string keys: [{invalid_keys_str}]. "
            "Python keyword arguments (**kwargs) strictly require all keys to be strings."
        ),
        expected="A dictionary or Mapping with exclusively string keys representing keyword parameters.",
        how_to_fix=(
            "If you intended to pass keyword arguments (**kwargs) for the randomizer:",
            "  -> Ensure all dictionary keys are string names. Example: (int, {\"min_value\": 10, \"max_value\": 50})",
            "If you intended to generate/fetch a literal tuple containing a dictionary:",
            "  -> Pass the type or structure directly without the 2-element (type, dict) collision shape.",
            "     Example: tuple or (int, dict)",
        ),
        context="Validation of keyword argument parameters inside bulk randomization item configuration.",
        exception=TypeError,
    )


_DESIGN_NOTES = """
# raise_not_all_keys_are_str Exception Helper

## Conceptual Overview
- Type: Exception Raising Utility.
- Purpose: Validates that all keys within a bulk input specification mapping (`kwargs`) are valid strings.
- Role in Architecture: Guards the bulk processing extraction pipeline against malformed keyword arguments where non-string keys would break `**kwargs` unpacking.

## Execution Flow & Architecture

1. **Invalid Key Inspection:** Inspects the second element of the specification tuple if it forms a valid `Mapping`, isolating keys that violate the `str` type constraint.
2. **Diagnostic Formatting:** Formats invalid keys with their runtime types for clear reporting.
3. **Structured Raising:** Instantiates and raises a comprehensive `RandomizeError` wrapping a `TypeError` with explicit guidance on how to fix bulk specification syntax.
"""