from collections.abc import Callable
from typing import Any
# Outers
from ..get_randomizer import get_randomizer


def bulk_get_randomizers(
    types: list[type | Any] | tuple[type | Any, ...] | dict[str, type | Any],
) -> tuple[Callable[[], Any] | None, ...] | dict[str, Callable[[], Any] | None]:
    """Retrieves callable randomizer functions for multiple types at once.

    Args:
        types: A sequence (list/tuple) of types to return a tuple of randomizer functions,
               or a dictionary of {name: type} to return a dictionary of {name: randomizer}.

    Returns:
        A tuple or dictionary containing callable randomizer functions (or None if not found).

    Raises:
        TypeError: If the input parameter 'types' is not a list, tuple, or dict.
    """
    if isinstance(types, dict):
        return {key: get_randomizer(val_type) for key, val_type in types.items()}

    if isinstance(types, (list, tuple)):
        return tuple(get_randomizer(val_type) for val_type in types)

    raise TypeError(
        f"Expected 'types' to be a list, tuple, or dict, but received {type(types).__name__}."
    )