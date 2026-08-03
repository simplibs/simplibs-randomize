from __future__ import annotations
from random import choice
from typing import Any
from typing import Self


def validate_choices_items(items: tuple[Any, ...]) -> None:
    if not items:
        raise ValueError("Choises musí obsahovat alespoň jednu položku")

    if len(set(items)) != len(items):
        raise ValueError("Choises nesmí obsahovat duplicitní položky")

from typing import Self
from random import choice
from typing import Any


class Choices(tuple):
    """Immutable collection of values for random selection."""

    def __new__(
        cls: tuple,
        *items: Any,
        validate: bool = True
    ) -> tuple[Any]:
        if validate:
            validate_choices_items(items)
        return super().__new__(cls, items)

    def get_random(self) -> Any:
        return choice(self)
