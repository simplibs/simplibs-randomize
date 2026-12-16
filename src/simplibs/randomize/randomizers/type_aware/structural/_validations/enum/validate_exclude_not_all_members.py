from enum import Enum
from typing import Iterable
# Outers
from ......exceptions import RandomizeError


def validate_exclude_not_all_members(
    enum_type: type[Enum],
    exclude: Iterable[Enum] | None
) -> None:
    """Validates that exclude does not remove all enum members."""

    if exclude is None:
        return

    exclude_set = set(exclude)

    if len(list(enum_type)) > len(set(exclude_set)):
        return

    raise RandomizeError(
        error_name="RANDOMIZE_ENUM_NO_MEMBERS_LEFT_ERROR",
        label="exclude",
        # Ordering ensures a stable and predictable order of elements in tests
        value=sorted(list(exclude_set), key=lambda x: x.name),
        problem="All Enum members are excluded; no candidates remain.",
        expected="At least one Enum member must remain available.",
        how_to_fix=(
            "Remove at least one member from the exclude list.",
        ),
        context="Validation of exclude coverage in randomize_enum().",
        exception=ValueError,
    )


_DESIGN_NOTES = """
# validate_exclude_not_all_members Exception Helper

## Conceptual Overview
- Type: Conditional Range Coverage Validation Utility.
- Purpose: Enforces that excluding members via `exclude` leaves at least one valid candidate available in `randomize_enum()`.
- Role in Architecture: Guards enum generation against full-exclusion deadlocks where candidate selection would be impossible.

## Execution Flow & Architecture

1. **Presence Check:** Returns immediately if `exclude` is `None`.
2. **Coverage Comparison:** Compares total enum member count (`len(list(enum_type))`) against unique excluded members (`len(set(exclude))`). Returns silently if at least one member remains.
3. **Structured Raising:** If all members are excluded, raises a `RandomizeError` wrapping a `ValueError` indicating that no candidates remain.
"""