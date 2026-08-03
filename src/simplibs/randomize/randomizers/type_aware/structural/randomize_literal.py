import random
from typing import Any, get_origin, get_args, Literal
# Outers
from ....tools.value_type_name import value_type_name
# Inners
from ._validations.literal import (
    validate_literal_type_is_literal,
    validate_literal_type_has_values,
)


@value_type_name("literal_type")
def randomize_literal(
    literal_type: Any = Literal,
) -> Any:
    """
    Generate a random value based on a Literal type.

    Args:
        literal_type: Literal type containing allowed values.

    Returns:
        Randomly selected value from the Literal values.
    """

    # 1. Fallback pro nezadaný / obecný Literal
    if literal_type in (Literal, Any):
        return None

    # 2. Validations
    if not (
        get_origin(literal_type) is Literal
        and len(get_args(literal_type)) >= 1
    ):
        validate_literal_type_is_literal(literal_type)
        validate_literal_type_has_values(literal_type)

    # 3. Allowed values
    allowed_values = get_args(literal_type)

    # 4. Selection
    return random.choice(allowed_values)
