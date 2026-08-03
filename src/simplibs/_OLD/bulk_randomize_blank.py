from typing import Any
# Outers
from ..randomize import randomize


def bulk_randomize_blank(
    types: list[type | Any] | tuple[type | Any, ...] | dict[str, type | Any],
) -> tuple[Any, ...] | dict[str, Any]:
    """Generates composite values (tuple or dict) based on specified types.

    Args:
        types: A sequence (list/tuple) of types to return a tuple of values,
               or a dictionary of {name: type} to return a dictionary of {name: value}.

    Returns:
        A tuple of generated values or a dictionary mapping keys to values.

    Raises:
        TypeError: If the input parameter 'types' is not a list, tuple, or dict.
    """
    if isinstance(types, dict):
        return {key: randomize(val_type) for key, val_type in types.items()}

    if isinstance(types, (list, tuple)):
        return tuple(randomize(val_type) for val_type in types)

    raise TypeError(
        f"Expected 'types' to be a list, tuple, or dict, but received {type(types).__name__}."
    )