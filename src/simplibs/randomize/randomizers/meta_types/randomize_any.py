from typing import Any
from random import choice
# Outers
from ...get_randomizer import get_randomizer
# Inners
from ._validations import validate_choices


def randomize_any(
    *choices: Any,
    validate: bool = True
) -> Any:
    """Vygeneruje náhodnou hodnotu pro typ Any z vybraných candidate typů.

    Pokud nejsou zadány žádné candidate typy, použije se jako výchozí typ `str`.

    Args:
        *choices: Kandidátní datové typy, ze kterých se má náhodně vybírat.
        validate: Zda se má provést validace přítomnosti typů v globálním registru.
            Při předávání lokálních typů/instancí nastavte na False.

    Returns:
        Vygenerovaná náhodná hodnota na základě jednoho z vybraných typů.
    """

    # 1. Validation
    if validate:
        validate_choices(choices)

    # 2. Type selection
    selected_type = choice(choices) if choices else str

    # 3. Randomizer
    randomize = get_randomizer(selected_type)

    # 4. Calculation
    return randomize()
