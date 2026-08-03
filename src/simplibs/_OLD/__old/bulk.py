from typing import Any

from .randomize import randomize
from .get_randomizer import get_randomizer


def _normalize_spec(item: Any, /) -> tuple[Any, dict[str, Any]]:
    """Sjednotí zadání položky na dvojici (typ, kwargs).

    Args:
        item: Buď samotný datový typ, nebo tuple (typ, kwargs slovník).

    Returns:
        Dvojice (value_type, kwargs), kde kwargs je vždy slovník
        (prázdný, pokud nebyl zadán).

    Raises:
        ValueError: Pokud je item tuple, ale nemá přesně 2 prvky, pokud
            druhý prvek není dict, nebo pokud klíče dictu nejsou str
            (kwargs musí jít rozbalit jako **kwargs).
    """
    if not isinstance(item, tuple):
        return item, {}

    # 1. Kontrola počtu prvků
    if len(item) != 2:
        raise ValueError(
            f"Tuple zadání musí mít přesně 2 prvky (typ, kwargs), "
            f"obdrženo {len(item)}: {item!r}"
        )

    value_type, kwargs = item

    # 2. Kontrola, že druhý prvek je dict
    if not isinstance(kwargs, dict):
        raise ValueError(
            f"Druhý prvek tuple zadání musí být dict s kwargs, "
            f"obdrženo {type(kwargs).__name__}: {kwargs!r}"
        )

    # 3. Kontrola, že klíče dictu jsou str (nutné pro **kwargs rozbalení)
    if not all(isinstance(key, str) for key in kwargs):
        raise ValueError(
            f"Klíče kwargs slovníku musí být str, obdrženo: {kwargs!r}"
        )

    return value_type, kwargs


def _resolve_single(item: Any, /, *, get_randomizers: bool) -> Any:
    """Vyřeší jednu položku - vrátí buď randomizér, nebo náhodnou hodnotu.

    Args:
        item: Zadání položky (typ nebo tuple (typ, kwargs)).
        get_randomizers: Určuje, zda se má vrátit randomizér místo hodnoty.

    Returns:
        Randomizér (Callable), nebo vygenerovaná náhodná hodnota.
    """
    value_type, kwargs = _normalize_spec(item)

    if get_randomizers:
        return get_randomizer(value_type)

    return randomize(value_type, **kwargs)


def _bulk_sequence(items: tuple[Any, ...], /, *, get_randomizers: bool) -> tuple[Any, ...]:
    """Zpracuje položky zadané jako pozicionální argumenty.

    Args:
        items: Tuple položek (typ nebo tuple (typ, kwargs)).
        get_randomizers: Určuje, zda se mají vracet randomizéry místo hodnot.

    Returns:
        Tuple výsledků ve stejném pořadí, v jakém byly položky zadány.
    """
    return tuple(
        _resolve_single(item, get_randomizers=get_randomizers)
        for item in items
    )


def _bulk_mapping(items: dict[str, Any], /, *, get_randomizers: bool) -> dict[str, Any]:
    """Zpracuje položky zadané jako pojmenovaný slovník.

    Args:
        items: Slovník {jméno: položka}, kde položka je typ
            nebo tuple (typ, kwargs).
        get_randomizers: Určuje, zda se mají vracet randomizéry místo hodnot.

    Returns:
        Slovník {jméno: výsledek} se zachovanými klíči.
    """
    return {
        name: _resolve_single(item, get_randomizers=get_randomizers)
        for name, item in items.items()
    }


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
        return _bulk_mapping(items[0], get_randomizers=get_randomizers)

    # 2. Standardní pozicionální varianta
    return _bulk_sequence(items, get_randomizers=get_randomizers)