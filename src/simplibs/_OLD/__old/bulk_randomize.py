from typing import Any
# Inners
from ._randomize_item import _randomize_item


from typing import Any
# Inners
from .validations import raise_if_invalid_bulk_types
# Outers
from ..randomize import randomize



def bulk_randomize(
    types: list[Any] | tuple[Any, ...] | dict[str, Any],
    *,
    get_radomizers: bool = False
) -> tuple[Any, ...] | dict[str, Any]:
    """Generates composite values (tuple or dict) with optional parameters per type."""
    if not isinstance(types, (list, tuple, dict)):
        raise_invalid_bulk_types(types)

    if isinstance(types, dict):
        return {key: _randomize_item(spec, get_radomizers) for key, spec in types.items()}

    return tuple(_randomize_item(spec, get_radomizers) for spec in types)










def bulk_randomize(
    types: list[Any] | tuple[Any, ...] | dict[str, Any],
) -> tuple[Any, ...] | dict[str, Any] | None:
    """Generates composite values (tuple or dict) with optional parameters per type.

    Args:
        types: Sequence or dictionary of types/configurations.
               Each element can be a type (e.g., int) or a tuple of (type, kwargs_dict)
               such as (int, {"min_value": 10, "max_value": 50}).

    Returns:
        A tuple or dictionary of generated values.
    """
    if isinstance(types, dict):
        return {key: _randomize_item(spec) for key, spec in types.items()}

    if isinstance(types, (list, tuple)):
        return tuple(_randomize_item(spec) for spec in types)

    # Zde přijde tvoje vlastní validační raise funkce
    raise_invalide_bulk_types_input(types)

from ..get_randomizer import get_randomizer
from ..randomize import randomize


"""
1. zadávání jen typy
2. zadávání tuple typ + kwargs

3. zadávání dict str + typ
4. Zadávání dict str + tuple typ + kwargs





"""

def bulk_randomizer(
    *items: Any,
    get_radomizers: bool = False
):

    # 1. Získání randomizérů
    if get_radomizers:
        return (
            get_randomizer(
                item if isinstance(item, tuple) else item
            ) for item in items
        )

    # 2. Získání hodnot
    return (
        randomize(
            *item if isinstance(item, tuple) else item
        ) for item in items
    )

def bulk_randomizer_for_dict(
    items: dict[str, Union[Any | tuple[Any, dict[str, Any]]]],
    get_radomizers: bool = False
):
    result_dict = {}

    # 1. Získání randomizérů
    if get_radomizers:

        return (
            get_randomizer(
                item[0] if isinstance(item, tuple) else item
            ) for item in items
        )

    # 2. Získání hodnot
    return (
        randomize(
            *item if isinstance(item, tuple) else item
        ) for item in items
    )