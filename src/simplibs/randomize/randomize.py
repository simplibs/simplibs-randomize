from typing import Any
# Outers
from ...get_randomizer import get_randomizer
from ...exceptions import RandomizeError
# Inners
from ._validations import raise_randomizer_execution_failed, raise_randomizer_not_found



def randomize(
    value_type: Any = None,
    **kwargs
) -> Any:
    """Vygeneruje náhodnou hodnotu na základě předaného datového typu.

    Args:
        value_type: Datový typ, podle kterého se dohledá příslušný randomizér
            (např. int, str, dict[str, int], atd.).
        **kwargs: Dodatečné parametry předávané přímo získanému randomizéru.

    Returns:
        Vygenerovaná náhodná hodnota daného typu, nebo None, pokud byl
        value_type rovněž None.
    """

    # 1. Odfiltrování None hodnoty
    if value_type is None:
        return None

    # 2. Získání randomizeru nebo výjimka
    randomizer = get_randomizer(value_type)
    if randomizer is None:
        raise_randomizer_not_found(value_type)

    # 3. Předání typu do kwargs (je-li třeba)
    param_name = getattr(randomizer, "_value_type_name", None)
    if param_name is not None:
        # noinspection PyTypeChecker
        kwargs.setdefault(param_name, value_type)

    # 4. Výpočet a vrácení výsledku
    try:
        return randomizer(**kwargs)

    # 5. Zpracování případné výjimky
    except Exception as err:
        # noinspection PyTypeChecker
        raise_randomizer_execution_failed(
            value_type=value_type,
            randomizer=randomizer,
            kwargs=kwargs,
            original_exception=err,
        )
