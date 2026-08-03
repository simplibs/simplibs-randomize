import random
from typing import Any
from collections.abc import Iterable
from enum import Enum, EnumType
# Outers
from ....tools.value_type_name import value_type_name
# Inners
from ._validations.enum import (
    validate_enum_type_is_class,
    validate_enum_type_is_enum,
    validate_enum_type_has_members,
    validate_exclude_is_iterable_or_none,
    validate_exclude_members_belong_to_enum,
    validate_exclude_not_all_members,
)


@value_type_name("enum_type")
def randomize_enum(
    enum_type: type[Enum] = Enum,
    *,
    exclude: Iterable[Enum] | None = None,
) -> Enum | None:
    """
    Generate a random Enum member based on a provided Enum type.

    Args:
        enum_type: Enum class from which a value is selected.
        exclude: Optional iterable of Enum members to exclude.

    Returns:
        Randomly selected Enum member (not in exclude).
    """

    # 1. Fallback pro nezadanou / obecnou třídu Enum
    if enum_type in (Enum, EnumType, Any):
        return None

    # 2. Validations
    if not (
        isinstance(enum_type, type)
        and issubclass(enum_type, Enum)
        and len(list(enum_type)) >= 1
        and (exclude is None or isinstance(exclude, Iterable))
        and (exclude is None or all(isinstance(item, enum_type) for item in exclude))
        and (exclude is None or len(list(enum_type)) > len(set(exclude)))
    ):
        validate_enum_type_is_class(enum_type)
        validate_enum_type_is_enum(enum_type)
        validate_enum_type_has_members(enum_type)
        validate_exclude_is_iterable_or_none(exclude)
        validate_exclude_members_belong_to_enum(enum_type, exclude)
        validate_exclude_not_all_members(enum_type, exclude)

    # 3. Exclusion
    excluded = set(exclude or ())

    # 4. Candidates
    candidates = [item for item in enum_type if item not in excluded]

    # 5. Selection
    return random.choice(candidates)
