from __future__ import annotations
from collections.abc import MutableMapping, Iterator
from typing import Any


class UserRandomizers(MutableMapping):
    """Slovník s vlastní validací při vkládání položek."""

    def __init__(self) -> None:
        self._data: dict[Any, Any] = {}

    # --- povinné dundery, ze kterých MutableMapping odvodí zbytek ---
    def __getitem__(self, key: Any) -> Any:
        return self._data[key]

    def __setitem__(self, key: Any, value: Any) -> None:
        self._validate(key, value)
        self._data[key] = value

    def __delitem__(self, key: Any) -> None:
        del self._data[key]

    def __iter__(self) -> Iterator[Any]:
        return iter(self._data)

    def __len__(self) -> int:
        return len(self._data)

    def __repr__(self) -> str:
        return f"{type(self).__name__}({self._data!r})"

    # --- místo pro tvá pravidla ---
    def _validate(self, key: Any, value: Any) -> None:
        if key is None:
            raise ValueError("Klíč nesmí být None")
        # další pravidla si sem doplníš / přepíšeš v podtřídě

    # --- explicitní API, o které ti šlo ---
    def add(self, key: Any, value: Any) -> None:
        self[key] = value  # projde přes __setitem__ -> _validate

    def remove(self, key: Any) -> None:
        del self[key]

    def contains(self, key: Any) -> bool:
        return key in self._data