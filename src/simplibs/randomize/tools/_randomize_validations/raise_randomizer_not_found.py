from typing import Any
# Outers
from ...exceptions import RandomizeError


def raise_randomizer_not_found(
    value_type: Any,
    *,
    local: bool = False
) -> None:
    """Raises an exception indicating that no randomizer was found for the specified type."""

    type_name = getattr(value_type, "__name__", str(value_type))

    raise RandomizeError(
        error_name="RANDOMIZER_NOT_FOUND",
        exception=KeyError,
        label="value_type",
        value=value_type,
        problem=(
            f"No registered randomizer found for '{type_name}'.",
            "The system cannot generate values for this type.",
        ),
        expected="A built-in supported type or a custom registered generator.",
        context=(
            f"Target type: {type_name}",
            f"Type representation: {value_type!r}",
            f"Lookup scope: {'LOCAL_RANDOMIZERS ' if local else ''}"
            f"GLOBAL_RANDOMIZERS, SUBCLASSES_RANDOMIZERS, USER_RANDOMIZERS",
        ),
        how_to_fix=(
            f"Register a custom randomizer for '{type_name}':",
            f"{'USER_RANDOMIZERS' if not local else 'local_randomizer'}.add({type_name}, my_generator_func)",
            "Or verify that the target type was specified correctly.",
        ),
    )


_DESIGN_NOTES = """
# raise_randomizer_not_found Exception Helper

## Conceptual Overview
- Type: Exception Raising Utility.
- Purpose: Signals that a requested target type or annotation cannot be resolved to any available randomizer callable.
- Role in Architecture: Serves as the primary missing-lookup guard during type resolution, informing users of unmapped types and providing clear remediation steps.

## Execution Flow & Architecture

1. **Type Name Resolution:** Safely extracts the display name of the target `value_type` using `__name__` or falls back to its string representation.
2. **Context Adaptation:** Adjusts the error metadata context based on whether the lookup scope was isolated (`local=True`) or standard global registries.
3. **Structured Raising:** Instantiates and raises a comprehensive `RandomizeError` wrapping a `KeyError` with detailed troubleshooting instructions for registry registration.
"""