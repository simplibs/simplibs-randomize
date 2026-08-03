from typing import Any
from ...randomize import randomize
from ...get_randomizer import get_randomizer

def _randomize_item(
    item: Any,
    get_radomizers: bool = False
) -> Any:
    """Evaluates a single item for bulk randomization.

    Accepts either a type directly, or a tuple of (type, kwargs_dict) / (type, *args).
    """

    # Pokud je položka tuple, rozbalujeme
    if isinstance(item, tuple) and len(item) > 0:
        val_type = item[0]

        # Varianta 1: (typ, {"kwarg1": val1, ...})
        if len(item) == 2 and isinstance(item[1], dict):
            return randomize(val_type, **item[1])

        # Varianta 2: (typ, arg1, arg2, ...) -> rozbalení pozicových parametrů (pokud randomize podporuje)
        # Případně lze striktně vyžadovat dict jako druhý prvek: (typ, kwargs)
        return get_randomizer(item[0]) if get_radomizers else randomize(*item)

    # Pokud je to přímo typ/hodnota
    return get_randomizer(item) if get_radomizers else randomize(item)