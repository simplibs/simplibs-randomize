from typing import Any

from ._helpers import process_item


def bulk_randomizer(
    *items: Any,
    get_randomizers: bool = False,
) -> Any:
    """Hromadně vygeneruje náhodné hodnoty nebo dohledá randomizéry.

    Args:
        *items: Jedna nebo více položek. Každá je buď datový typ, nebo
            tuple (typ, kwargs slovník). Pokud je zadána jediná položka
            a je typu dict, výsledek se vrátí jako slovník se zachovanými
            klíči (hodnoty ve slovníku pak mají stejný formát jako
            jednotlivé položky - typ nebo tuple (typ, kwargs)).
        get_randomizers: Určuje, zda se mají vracet randomizéry (Callable)
            namísto vygenerovaných hodnot.

    Returns:
        Tuple výsledků (pro pozicionální zadání), nebo slovník výsledků
        (pokud byl zadán jediný slovník).
    """
    # 1. Rozpoznání dict varianty (jediný argument, který je slovník)
    if len(items) == 1 and isinstance(items[0], dict):
        return {
            name: process_item(item, get_randomizers=get_randomizers)
            for name, item in items[0].items()
        }

    # 2. Standardní pozicionální varianta
    return tuple(
        process_item(item, get_randomizers=get_randomizers)
        for item in items
    )

