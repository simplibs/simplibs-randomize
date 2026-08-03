from collections.abc import Callable, Iterator, MutableMapping, Mapping, Iterable
from typing import Any, TypeVar
# Inners
from ._validations import validate_key_is_none, validate_value_is_not_callable

# Annotations
# K = typ klíče, V = typ hodnoty (musí být volatelné/Callable)
K = TypeVar("K")
V = TypeVar("V", bound=Callable[..., Any])


class RandomizerBase(MutableMapping[K, V]):
    """Slovník s vlastní validací při vkládání položek pro registraci randomizérů."""

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        """Inicializuje instanci registru a provede validaci případných úvodních dat."""
        # update() automaticky zavolá __setitem__, takže proběhne validace i při vytvoření
        self._randomizers: dict[K, V] = {}
        self.update(*args, **kwargs)

    # --------------------------------------
    # Povinné dundery pro MutableMapping
    # --------------------------------------

    def __getitem__(self, key: K) -> V:
        """Vrátí zaregistrovanou funkci pro daný klíč."""
        return self._randomizers[key]

    def __setitem__(self, key: K, value: V) -> None:
        """Uloží dvojici klíč-hodnota po úspěšné validaci vstupu."""
        if key is None or not callable(value):
            validate_key_is_none(key)
            validate_value_is_not_callable(key, value)

        self._randomizers[key] = value

    def __delitem__(self, key: K) -> None:
        """Odstraní záznam z registru podle klíče."""
        del self._randomizers[key]

    def __iter__(self) -> Iterator[K]:
        """Vrátí iterátor přes klíče registru."""
        return iter(self._randomizers)

    def __len__(self) -> int:
        """Vrátí celkový počet zaregistrovaných položek."""
        return len(self._randomizers)

    def __repr__(self) -> str:
        """Vrátí textovou reprezentaci registru."""
        return f"{type(self).__name__}({self._randomizers!r})"

    # --------------------------------------
    # Volitelná explicitní alias rozhraní
    # --------------------------------------

    def add(self, key: K, value: V) -> None:
        """Přidá nový randomizér do registru (alias pro zápis přes hranaté závorky).

        Args:
            key: Datový typ nebo klíč, ke kterému se randomizér registruje.
            value: Volatelná funkce (Callable) generující hodnotu.

        Returns:
            None.
        """
        self[key] = value

    def add_many(self, mapping: Mapping[K, V]) -> None:
        """Přidá více randomizérů najednou ze zadaného slovníku nebo mappingu.

        Args:
            mapping: Slovník nebo Mapping dvojic (klíč, randomizér).

        Returns:
            None.
        """
        self.update(mapping)

    def remove(self, key: K) -> V | None:
        """Odstraní zadaný klíč z registru a vrátí jeho randomizér.

        Args:
            key: Datový typ nebo klíč, který má být z registru odstraněn.

        Returns:
            Původně zaregistrovaná funkce (Callable), nebo None, pokud klíč v registru nebyl.
        """
        return self.pop(key, None)

    def remove_many(self, keys: Iterable[K]) -> None:
        """Hromadně odstraní více klíčů z registru.

        Pokud některý z klíčů v registru neexistuje, ticho ho přeskočí.

        Args:
            keys: Kolekce nebo iterovatelný objekt klíčů k odstranění.

        Returns:
            None.
        """
        for key in keys:
            self.pop(key, None)