import random
from typing import Any
from collections.abc import Iterable
from enum import Enum, EnumType
# Outers
from ....tools.decorator import value_type_name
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
    Generates a random Enum member from a provided Enum class.

    Parameters:
        enum_type (type[Enum], optional):
            Enum class from which a member is selected.
            Defaults to Enum.
        exclude (Iterable[Enum] | None, optional):
            Optional iterable of specific Enum members to exclude from selection.
            Defaults to None.

    Returns:
        Enum | None:
            Randomly selected Enum member, or None if an unparameterized base Enum is provided.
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


_DESIGN_NOTES = """
# randomize_enum

## Conceptual Overview
- Type: `enum.Enum` (Enumeration Class).
- Purpose: Selects an instance member from a Python `Enum` class while supporting exclusions.
- Use Case: Used for generating mock status flags, domain modes, roles, multi-state machine states, 
  and categorical properties.

## Purpose & Architecture
`randomize_enum` is a structural type-aware randomizer decorated with `@value_type_name("enum_type")`. 
It validates that the input class derives from `enum.Enum`, filters out any excluded members, 
and uniformly selects a member from the remaining candidates.

## Design & Implementation Details
- Decorator Integration: Decorated with `@value_type_name("enum_type")`, enabling `randomize()` 
  to automatically pass target Enum classes into `enum_type`.
- Unbound Fallback: If generic `Enum`, `EnumType`, or `Any` is provided, returns `None` safely.
- Member Exclusion (`exclude`): Converts `exclude` into a set and filters candidate members 
  out of `list(enum_type)`.
- Fast-path Validation: Verifies that `enum_type` is a non-empty `Enum` class, that `exclude` items belong 
  to the given Enum class, and that not all members are excluded (preventing empty candidate selection).

## Default Values & Edge Cases
- Default: `enum_type = Enum`, `exclude = None`.
- Full Exclusion Protection: Explicitly validates that `len(enum_type) > len(set(exclude))`, raising an 
  error if all members are excluded.
- IntEnum / StrEnum Support: Compatible with standard `Enum` subclasses as well as `IntEnum`, `StrEnum`, 
  and custom enum implementations.
"""