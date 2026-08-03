from collections.abc import Mapping
from typing import Any
# Inners
from ._validations import raise_not_all_keys_are_str


def extract_type_and_kwargs(
    item: Any,
) -> tuple[Any, Mapping[str, Any]]:
    """Normalizuje vstupní položku na dvojici (value_type, kwargs).

    Args:
        item: Zadání položky (typ, nebo tuple (typ, kwargs/Mapping)).

    Returns:
        Dvojici (value_type, kwargs_dict).
    """

    # 1. Detekce předání kwargs
    # tuple o 2 prvcích, kde druhý prvek je Mapping (dict nebo Kwargs)
    if (
        isinstance(item, tuple)
        and len(item) == 2
        and isinstance(item[1], Mapping)
    ):

        # 1.1. Validace klíčů v kwargs
        if not all(isinstance(key, str) for key in item[1]):
            raise_not_all_keys_are_str(item)

        # 1.2 Navrácení value_type a slovníku s kwargs
        return item[0], item[1]

    # 2. Navrácení value_type a prázdného slovníku
    return item, {}

