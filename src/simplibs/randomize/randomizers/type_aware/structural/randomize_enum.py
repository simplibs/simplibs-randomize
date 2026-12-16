import random
from collections.abc import Iterable
from enum import Enum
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
    enum_type: type[Enum],
    *,
    exclude: Iterable[Enum] | None = None,
) -> Enum:
    """
    Generates a random Enum member from a provided Enum class.

    Args:
        enum_type: Enum class from which a member is selected. The base class Enum itself has no members
            and is rejected.
        exclude: Optional iterable of specific Enum members to exclude from selection.
            Defaults to None.

    Returns:
        Randomly selected Enum member.
    """

    # 1. Snapshot of exclude (a one-shot iterator would be used up by the validations)
    if isinstance(exclude, Iterable):
        exclude = tuple(exclude)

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
- Type: Enum class (`type[Enum]`).
- Purpose: Selects a random member of a concrete Enum class, optionally leaving some members out.
- Use Case: Used for generating mock status, category and mode values.

## Purpose & Architecture
`randomize_enum` is a type-aware structural randomizer decorated with `@value_type_name("enum_type")`,
so `randomize(Color)` binds `Color` into `enum_type` automatically.

## Design & Implementation Details
- Required Parameter: `enum_type` has no default. A default could only be the base `Enum`, which has no members
  and cannot produce a value.
- No Silent Fallback: The bare `Enum`, `EnumType` and `Any` are not special-cased any more. They reach the
  validations and raise (`RANDOMIZE_ENUM_EMPTY_ERROR`, `RANDOMIZE_TYPE_ORIGIN_ERROR`), because returning `None` instead of a member
  would put wrong data into a result without any error.
- Fast-path Validation: Verifies a class, an Enum subclass with at least one member, and a valid `exclude`.
- One-shot Iterables: `exclude` is turned into a tuple first, so a generator or an iterator is not used up by the
  validations before the exclusion is applied.
- Exclusion & Selection: Candidates are the members that are not excluded, one is drawn with `random.choice`.

## Default Values & Edge Cases
- Default: `exclude = None`.
- Excluding every member: Raises, because no candidate would remain.
- Inside collections: `list[Color]` works, because the collections call `randomize(Color)`, which binds the class.
"""
