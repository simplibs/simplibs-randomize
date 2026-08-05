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

    if len(list(enum_type)) > len(set(exclude)):
        return

    raise RandomizeError(
        error_name="NO AVAILABLE MEMBERS",
        label="exclude",
        value=list(exclude),
        problem="All Enum members are excluded; no candidates remain.",
        expected="At least one Enum member must remain available.",
        how_to_fix=(
            "Remove at least one member from the exclude list.",
        ),
        context="Validation of exclude coverage in randomize_enum().",
        exception=ValueError,
    )
