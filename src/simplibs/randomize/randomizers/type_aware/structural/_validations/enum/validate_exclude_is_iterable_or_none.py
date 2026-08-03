from typing import Any
from collections.abc import Iterable
# Outers
from ......exceptions import RandomizeError


def validate_exclude_is_iterable_or_none(
    exclude: Any
) -> None:
    """Validates that exclude is either None or an iterable."""

    if exclude is None or isinstance(exclude, Iterable):
        return

    raise RandomizeError(
        error_name="INVALID PARAMETER TYPE",
        label="exclude",
        value=exclude,
        problem="The exclude parameter is not None and not an iterable.",
        expected="None or an iterable of Enum members.",
        how_to_fix=(
            "Pass None or an iterable such as a list or tuple.",
            "Example: randomize_enum(Color, exclude=[Color.RED])",
        ),
        context="Validation of exclude parameter type in randomize_enum().",
        exception=TypeError,
    )
