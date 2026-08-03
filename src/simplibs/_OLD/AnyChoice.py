import random
from typing import Any


class AnyChoice:
    """
    Represents a selection of types for Any randomization.

    Attributes:
        _types: A list or tuple of types to choose from.
    """

    _types: tuple[Any]

    @classmethod
    def get_random_type(cls) -> Any:
        """
        Selects one type from the provided types.

        Returns:
            One randomly selected type.
        """
        return random.choice(cls._types)

