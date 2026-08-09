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
                "The provided choices contain unsupported types for Any.",
                f"Unsupported items: {unknown_types!r}.",
            ),
            expected="Registered types in global scope.",
            how_to_fix=(
                "For Any, you can only specify choices using defined types.",
                "You can register them globally as: USER_RANDOMIZERS.add(MyLocalType, my_randomizer).",
                "Alternatively, if you are using a local registry, use its instance methods",
                "instead of global registry functions, which will automatically include your defined items.",
                "You can also suppress validation if you are certain about the values.",
                "Example: randomize_any(MyLocalType, validate=False)",
            ),
            context="Validation of candidate types in randomize_any().",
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