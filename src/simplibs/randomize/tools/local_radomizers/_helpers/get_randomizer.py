from typing import Any, Callable, get_origin, TYPE_CHECKING
# Inners
from ....dictionaries import GLOBAL_RANDOMIZERS, SUBCLASSES_RANDOMIZERS
# Annotations
if TYPE_CHECKING:
    from ..LocalRandomizers import LocalRandomizers


def get_randomizer(
    self: "LocalRandomizers",
    value_type: Any,
) -> Callable[..., Any] | None:
    """Dohledá randomizér v lokálním registru s prioritním vyhledáváním.

    Vyhledávání probíhá v 5 krocích po prioritách: v každém kroku má
    lokální registr přednost před globálním.

    Args:
        self: Instance lokálního registru (LocalRandomizers).
        value_type: Datový typ nebo hodnota pro dohledání randomizéru.

    Returns:
        Volatelná funkce (Callable) randomizéru, nebo None při neúspěchu.
    """

    # 1. Odfiltrování None hodnoty
    if value_type is None:
        return None

    # 2. Načtení registrů (lokální -> globální)
    registries = (self, GLOBAL_RANDOMIZERS)

    # 3. Přímé hledání podle klíče
    for reg in registries:
        if value_type in reg:
            return reg[value_type]

    # 4. Hledání podle origin typu
    _origin = get_origin(value_type)
    if _origin is not None:
        for reg in registries:
            if _origin in reg:
                return reg[_origin]

    # 5. Hledání podle typu předané hodnoty
    _val_type = type(value_type)
    for reg in registries:
        if _val_type in reg:
            return reg[_val_type]

    # 6. Hledání podle dědičnosti (subclasses)
    if isinstance(value_type, type):

        # 6.1 Nejprve lokální registr (s defenzivní kontrolou klíčů)
        for base_type, randomizer in self.items():
            if (
                isinstance(base_type, type)
                and issubclass(value_type, base_type)
            ):
                return randomizer

        # 6.2 Poté globální registr
        if SUBCLASSES_RANDOMIZERS:
            return SUBCLASSES_RANDOMIZERS.search(value_type)

    # 7. Nenalezeno
    return None