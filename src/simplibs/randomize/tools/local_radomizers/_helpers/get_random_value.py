from typing import Any, TYPE_CHECKING
# Outers
from ..._randomize_validations import (
    raise_randomizer_not_found,
    raise_randomizer_execution_failed
)
# Annotations
if TYPE_CHECKING:
    from ..LocalRandomizers import LocalRandomizers


# noinspection PyTypeChecker
def get_random_value(
    self: "LocalRandomizers",
    value_type: Any,
    **kwargs
) -> Any:

    # 1. Odfiltrování None hodnoty
    if value_type is None:
        return None

    # 2. Získání randomizeru nebo výjimka
    randomizer = self.get_randomizer(value_type)
    if randomizer is None:
        raise_randomizer_not_found(value_type, local=True)

    # 3. Předání typu do kwargs (je-li třeba)
    param_name = getattr(randomizer, "_value_type_name", None)
    if param_name is not None:
        kwargs.setdefault(param_name, value_type)

    # 4. Výpočet a vrácení výsledku
    try:
        return randomizer(**kwargs)

    # 5. Zpracování případné výjimky
    except Exception as err:
        raise_randomizer_execution_failed(
            value_type=value_type,
            randomizer=randomizer,
            kwargs=kwargs,
            original_exception=err,
        )
