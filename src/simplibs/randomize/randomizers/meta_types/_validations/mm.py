from typing import Any
# Outers
from ....exceptions import RandomizeError


def validate_choices(
    choices: tuple[Any, ...],
) -> None:
    """Validates that all passed candidate choices are registered in GLOBAL_RANDOMIZERS."""

    if not choices:
        return

    from ....registry.state import get_current_registry

    _RANDOMIZERS = get_current_registry()

    unknown_types = tuple(
        item
        for item in choices
        if item not in _RANDOMIZERS
    )

    if unknown_types:
        raise RandomizeError(
            error_name="UNSUPPORTED CHOICE TYPES",
            label="choices",
            value=unknown_types,
            problem=(
                "The following candidate types do not have registered randomizers in global scope:",
                f"{unknown_types!r}.",
            ),
            expected="Registered types (built-in defaults, USER_RANDOMIZERS, or SUBCLASSES_RANDOMIZERS).",
            how_to_fix=(
                "If these are valid local types or custom instances, disable global validation by passing 'validate=False'.",
                "Example: randomize_any(MyLocalType, validate=False)",
                "Alternatively, register a randomizer globally via USER_RANDOMIZERS.add(MyLocalType, my_randomizer).",
            ),
            context="Validation of candidate types against GLOBAL_RANDOMIZERS in randomize_any().",
            exception=TypeError,
        )


_DESIGN_NOTES = """
# validate_choices Exception Helper

## Conceptual Overview
- Type: Conditional Validation Utility.
- Purpose: Ensures that candidate choices passed to `randomize_any()` exist within global randomizer scopes when validation is enabled.
- Role in Architecture: Guards metadata/choice selections against unregistered or unrecognized types, informing users about global vs. local scope handling.

## Execution Flow & Architecture

1. **Empty Guard:** Safely returns immediately if no choices were provided.
2. **Unregistered Scan:** Scans choices against `GLOBAL_RANDOMIZERS` to isolate unknown types.
3. **Structured Raising:** If unknown choices are detected, instantiates and raises a comprehensive `RandomizeError` wrapping a `TypeError` with actionable troubleshooting options.
"""