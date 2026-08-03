from typing import Any, Callable, TypeVar
# Outers
from .RandomizerBase import RandomizerBase
from ._validations import raise_subclass_key_is_not_a_type

K = TypeVar("K", bound=type)  # Klíč MUSÍ být třída (type)
V = TypeVar("V", bound=Callable[..., Any])


class SubclassRandomizers(RandomizerBase[K, V]):
    """Specializovaný registr pro randomizéry vázané na dědičnost (subclassy).

    Vyžaduje, aby každý registrovaný klíč byl platnou třídou (isinstance(key, type)).
    """

    def __setitem__(self, key: K, value: V) -> None:
        """Uloží dvojici třída-randomizér po validaci, že klíč je skutečně třída."""
        # 1. Základní validace (key is not None, callable value) z rodiče
        super().__setitem__(key, value)

        # 2. Doménová validace specifická pro subclassy
        if not isinstance(key, type):
            raise_subclass_key_is_not_a_type(key)

    def search(self, value_type: Any) -> V | None:
        """Dohledá randomizér na základě dědičnosti (issubclass).

        Args:
            value_type: Datový typ, pro který se hledá odpovídající nadtřída.

        Returns:
            Zaregistrovaná funkce randomizéru (Callable), nebo None při neúspěchu.
        """
        # Pokud předaná hodnota není třída, subclassy nemá smysl prohledávat
        if not isinstance(value_type, type):
            return None

        # Procházení zaregistrovaných nadtříd
        for base_type, randomizer in self.items():
            if issubclass(value_type, base_type):
                return randomizer

        return None