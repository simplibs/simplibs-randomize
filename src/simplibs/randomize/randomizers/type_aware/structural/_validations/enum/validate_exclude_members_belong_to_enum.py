from enum import Enum
from typing import Iterable
# Outers
from ......exceptions import RandomizeError


def validate_exclude_members_belong_to_enum(
    enum_type: type[Enum],
    exclude: Iterable[Enum] | None
) -> None:
    """Validates that all exclude members belong to enum_type."""

    if exclude is None:
        return

    for item in exclude:
        if not isinstance(item, enum_type):
            raise RandomizeError(
                error_name="RANDOMIZE_ENUM_INVALID_MEMBER_ERROR",
                label="exclude",
                value=item,
                problem="The exclude list contains a value not belonging to enum_type.",
                expected="Only members of the provided Enum.",
                how_to_fix=(
                    "Ensure all excluded values belong to the same Enum.",
                    "Example: randomize_enum(Color, exclude=[Color.RED])",
                ),
                context="Validation of exclude membership in randomize_enum().",
                exception=ValueError,
            )


_DESIGN_NOTES = """
# validate_exclude_members_belong_to_enum Exception Helper

## Conceptual Overview
- Type: Conditional Membership Validation Utility.
- Purpose: Enforces that all items specified in the `exclude` collection are valid members of the target `enum_type` in `randomize_enum()`.
- Role in Architecture: Guards enum generation configurations against foreign or mismatched enum members in exclusions.

## Execution Flow & Architecture

1. **Presence Check:** Returns immediately if `exclude` is `None`.
2. **Iteration & Instance Check:** Iterates through items in `exclude`, validating `isinstance(item, enum_type)`.
3. **Structured Raising:** If an alien member is found, raises a `RandomizeError` wrapping a `ValueError` identifying the invalid element with usage examples.
"""