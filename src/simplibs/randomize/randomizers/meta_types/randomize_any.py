from typing import Any
from random import choice
# Inners
from ._validations import validate_choices


def randomize_any(
    *choices: Any,
) -> Any:
    """
    Generates a random value for the Any meta-type from candidate types or values.

    If no choices are provided, defaults to generating a string value.

    Parameters:
        *choices (Any):
            Candidate data types or values to randomly choose from.

    Returns:
        Any:
            Randomly generated value based on one of the selected choices.
    """
    from ...get_randomizer import get_randomizer

    # 1. Validation
    validate_choices(choices)

    # 2. Type selection
    selected_type = choice(choices) if choices else str

    # 3. Randomizer
    randomize = get_randomizer(selected_type)

    # 4. Calculation
    return randomize()


_DESIGN_NOTES = """
# randomize_any

## Conceptual Overview
- Type: `typing.Any` (Meta-type Fallback).
- Purpose: Serves as a dynamic fallback randomizer when type constraints are unconstrained 
  or specified as `Any`.
- Use Case: Used inside collection randomizers (e.g., heterogeneous lists or dictionaries), 
  untyped data mocking, and dynamic payloads.

## Purpose & Architecture
`randomize_any` is a meta-type randomizer that resolves generic `Any` types into concrete 
values by randomly selecting candidate types/keys and dispatching them to `get_randomizer`.

## Design & Implementation Details
- Default Behavior: When `choices` is empty, defaults to selecting `str` as the target type.
- Choice Engine: Uses `random.choice` to pick a candidate type from `choices`.
- Context-Aware Validation: Automatically validates all candidate choices against the currently 
  active registry scope (via `get_current_registry()`) to ensure every passed type is resolvable.
- Dispatch Mechanism: Looks up the selected type's registered generator function via 
  `get_randomizer` and invokes it with default arguments.

## Default Values & Edge Cases
- Default: `choices = ()` (falls back to `str`).
- Empty Choices: Always generates a random `str`.
- Unregistered Types: Passing choices that are missing from the active registry scope (global or local) 
  triggers an immediate `RandomizeError` with a detailed troubleshooting guide.
"""