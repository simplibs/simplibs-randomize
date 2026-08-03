from typing import Any, Callable
# Outers
from ...bulk_processor._helpers import extract_type_and_kwargs


def _process_methods(
    item: Any,
    method: Callable[..., Any],
    pass_kwargs: bool,
) -> Any:
    """Extrahuje parametry z položky a zavolá nad ní příslušnou metodu."""

    # 1. Získání parametrů
    val_type, kwargs = extract_type_and_kwargs(item)

    # 2. Výpočet a navrácení výsledku
    return (
        method(val_type, **kwargs)
        if pass_kwargs
        else method(val_type)
    )
