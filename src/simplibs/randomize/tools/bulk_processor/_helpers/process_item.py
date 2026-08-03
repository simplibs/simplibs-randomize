from typing import Any
# Inners
from .extract_type_and_kwargs import extract_type_and_kwargs
# Outers
from ....get_randomizer import get_randomizer
from ....randomize import randomize


def process_item(
    item: Any,
    *,
    get_randomizers: bool = False,
) -> Any:
    """Vyřeší jednu položku - vrátí buď randomizér, nebo náhodnou hodnotu.

    Args:
        item: Zadání položky (typ nebo tuple (typ, kwargs)).
        get_randomizers: Určuje, zda se má vrátit randomizér místo hodnoty.

    Returns:
        Randomizér (Callable), nebo vygenerovaná náhodná hodnota.
    """

    # 1. Extrakce typu a parametrů
    value_type, kwargs = extract_type_and_kwargs(item)

    # 2. Navrácení randomizéru nebo vygenerované hodnoty
    return (
        get_randomizer(value_type)
        if get_randomizers
        else randomize(value_type, **kwargs)
    )