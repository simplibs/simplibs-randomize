from collections.abc import Callable, Iterable
from typing import Any
from .randomize import randomize


def bulk_randomize_from_dict(
    values_dict: dict[str, type],
) -> dict[str, Any]:
    """
    Vygeneruje kompozitní hodnotu (tuple nebo dict) z hodnot jednotlivých inners.

    Parametry:
        inner_randomizes: generátory pro jednotlivé inner hodnoty (v pořadí).
        inner_names: jména inners, potřeba jen pokud container_type is dict.
        container_type: tuple nebo dict — určuje formát výsledku.

    Návratová hodnota:
        tuple hodnot (container_type=tuple), nebo dict jméno->hodnota (container_type=dict).
    """
    validate_values_dict()
    value_types = values_dict.values()
    value_names = values_dict.keys()
    values = [randomize(value_type) for value_type in value_types]
    return dict(zip(value_names, values))

