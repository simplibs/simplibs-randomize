from typing import Callable, Any
# Inners
from ._validations.raise_param_name_is_not_str import raise_param_name_is_not_str


def value_type_name(param_name: str) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """Dekorátor pro označení parametru funkce, do kterého se má předávat datový typ.

    Ukládá název parametru do atributu `_value_type_name` dekorované funkce,
    což umožňuje funkci `randomize()` automaticky vkládat cílový datový typ
    mezi kwargs argumenty.

    Args:
        param_name: Název parametru dekorované funkce (např. "dict_type").

    Returns:
        Dekorační funkce připravená k aplikaci na cílovou funkci.
    """

    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:

        # 1. Validace vstupu
        if not isinstance(param_name, str):
            raise_param_name_is_not_str(param_name, func)

        # 2. Přidání meta informace o jménu parametru
        func._value_type_name = param_name

        # 3. Navrácení funkce
        return func

    return decorator