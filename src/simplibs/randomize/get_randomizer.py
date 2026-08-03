from typing import Any, get_origin
# Inners
from .dictionaries import GLOBAL_RANDOMIZERS, SUBCLASSES_RANDOMIZERS


def get_randomizer(
    value_type: Any = None,
) -> Any:
    """Dohledá odpovídající funkci randomizéru pro daný datový typ.

    Vyhledávání probíhá v 5 krocích: podle přímého klíče, origin typu,
    typu samotné hodnoty a podle dědičnosti (subclass).

    Args:
        value_type: Datový typ nebo hodnota, pro kterou se má najít randomizér.

    Returns:
        Volatelná funkce (Callable) randomizéru, nebo None, pokud randomizér
        nebyl nalezen nebo byl value_type None.
    """

    # 1. Odfiltrování None hodnoty
    if value_type is None:
        return None

    # 2. Přímé hledání podle klíče
    if value_type in GLOBAL_RANDOMIZERS:
        return GLOBAL_RANDOMIZERS[value_type]

    # 3. Hledání podle origin typu
    _origin = get_origin(value_type)
    if _origin is not None and _origin in GLOBAL_RANDOMIZERS:
        return GLOBAL_RANDOMIZERS[_origin]

    # 4. Hledání podle hodnoty
    _value_type = type(value_type)
    if _value_type in GLOBAL_RANDOMIZERS:
        return GLOBAL_RANDOMIZERS[_value_type]

    # 5. Hledání podle třídy
    if SUBCLASSES_RANDOMIZERS:
        return SUBCLASSES_RANDOMIZERS.search(value_type)

    # 6. Nenalezeno
    return None