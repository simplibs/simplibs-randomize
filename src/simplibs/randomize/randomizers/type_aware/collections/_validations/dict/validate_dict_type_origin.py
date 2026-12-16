from typing import Any, get_origin, Dict
# Outers
from ......exceptions import RandomizeError


def validate_dict_type_origin(
    dict_type: Any
) -> None:
    """Validates that dict_type has dict as its origin."""

    if get_origin(dict_type) is dict or dict_type in (dict, Dict):
        return

    raise RandomizeError(
        error_name="RANDOMIZE_TYPE_ORIGIN_ERROR",
        label="dict_type",
        value=dict_type,
        problem="The dict_type origin is not 'dict'.",
        expected="A parameterized dict type such as dict[str, int].",
        how_to_fix=(
            "Ensure that you pass a parameterized dict type.",
            "Example: randomize_dict(dict[str, int])",
        ),
        context="Validation of dict_type origin in randomize_dict().",
        exception=TypeError,
    )


_DESIGN_NOTES = """
# validate_dict_type_origin Exception Helper

## Conceptual Overview
- Type: Conditional Type Origin Validation Utility.
- Purpose: Enforces that `dict_type` resolves to a Python `dict` origin in `randomize_dict()`.
- Role in Architecture: Guards dictionary generation configurations against unsupported or non-dictionary type hints.

## Execution Flow & Architecture

1. **Origin Check:** Uses `get_origin(dict_type) is dict` to evaluate compliance. Returns silently if valid.
2. **Structured Raising:** If the origin is not `dict`, raises a `RandomizeError` wrapping a `TypeError` with precise usage examples.
"""