from __future__ import annotations

from collections.abc import Iterator, Mapping, MutableMapping
from typing import Any, TypeVar

K = TypeVar("K")
V = TypeVar("V")

from ...randomizers import ALL_DEFAULT
from ._validations import validate_key_is_none, validate_value_is_not_callable


class RandomizersRegistry(MutableMapping[K, V]):
    """Registr mapující klíče (typy nebo jiné hashovatelné hodnoty) na randomizery.

    Použitelný jak pro globální singleton (fallback=ALL_DEFAULT), tak pro
    lokální registry, které buď spadají zpět na jiný RandomizersRegistry
    (typicky globální singleton), nebo nemají žádný fallback (fallback=None).
    """

    def __init__(
        self,
        fallback: Mapping[K, V] | None = ALL_DEFAULT,
    ) -> None:
        if (
            fallback is not ALL_DEFAULT
            and fallback is not None
            and not isinstance(fallback, RandomizersRegistry)
        ):
            raise TypeError(
                "Fallback musí být ALL_DEFAULT, instance RandomizersRegistry, nebo None."
            )

        self._core_randomizers = fallback
        self._user_randomizers: dict = {}
        self._subclass_index: dict = {}

    # ------------------------------------------------------------------
    # MutableMapping interface
    # ------------------------------------------------------------------

    def __setitem__(self, key: K, value: V) -> None:
        """Stores the key-value pair after input validation."""

        validate_key_is_none(key)
        validate_value_is_not_callable(key, value)

        self._user_randomizers[key] = value
        if isinstance(key, type):
            self._subclass_index[key] = value

    def __delitem__(self, key: K) -> None:
        """Removes a local override for the given key.

        Only clears the override in *this* registry — if the key is still
        resolvable through the fallback chain, lookups keep succeeding.
        """
        if key not in self._user_randomizers:
            raise KeyError(key)

        del self._user_randomizers[key]

        self._subclass_index.pop(key, None)

    def __getitem__(self, key: K) -> V:
        """Returns the registered generator callable for the given key."""

        if key in self._user_randomizers:
            return self._user_randomizers[key]

        if key in self._subclass_index:
            return self._subclass_index[key]

        if self._core_randomizers is not None:
            return self._core_randomizers[key]

        raise KeyError(key)

    def __contains__(self, key: object) -> bool:
        return (
            key in self._user_randomizers
            or key in self._subclass_index
            or (
                self._core_randomizers is not None
                and key in self._core_randomizers
            )
        )

    def __iter__(self) -> Iterator[K]:
        """Yields all resolvable keys, vlastní klíče první."""

        seen: set[K] = set()
        for key in self._user_randomizers:
            seen.add(key)
            yield key

        if self._core_randomizers is not None:
            for key in self._core_randomizers:
                if key not in seen:
                    seen.add(key)
                    yield key

    def __len__(self) -> int:
        """Returns the total number of resolvable, deduplicated keys."""
        return sum(1 for _ in self)

    def __repr__(self) -> str:
        fallback_repr = (
            "ALL_DEFAULT" if self._core_randomizers is ALL_DEFAULT else repr(self._core_randomizers)
        )
        return f"{type(self).__name__}(own={len(self._user_randomizers)}, fallback={fallback_repr})"

    # ------------------------------------------------------------------
    # Přetížení nativních metod
    # ------------------------------------------------------------------

    def clear(self) -> None:
        """Removes all local overrides. The fallback chain is left untouched."""
        self._user_randomizers.clear()
        self._subclass_index.clear()

    # ------------------------------------------------------------------
    # Extra API
    # ------------------------------------------------------------------

    @property
    def has_subclass(self):
        return bool(self._subclass_index)

    def subclass_search(self, value_type: Any) -> V | None:
        """Looks up a randomizer registered for a base class of `value_type`."""

        if not isinstance(value_type, type):
            return None

        for base_type, randomizer in self._subclass_index.items():
            if issubclass(value_type, base_type):
                return randomizer

        if hasattr(self._core_randomizers, "subclass_search"):
            return self._core_randomizers.subclass_search(value_type)

        return None

    def remove(self, key: K) -> V | None:
        """Removes only a locally registered override."""

        if key not in self._user_randomizers:
            return None

        value = self._user_randomizers.pop(key)

        self._subclass_index.pop(key, None)

        return value