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
                error_name="INVALID ENUM MEMBER",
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
