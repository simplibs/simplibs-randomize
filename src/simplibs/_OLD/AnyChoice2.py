import random
from typing import Any
# Outers
from ..tools.get_randomizer import get_randomizer
from ..tools.get_all_randomizer_keys import ALL_RANDOMIZER_KEYS


class AnyChoice:
    """
    Represents a selection of types for Any randomization.

    Attributes:
        choice: A tuple of valid types to choose from.
    """

    def __init__(
        self,
        *types: Any,
    ) -> None:
        # 1. Validation
        for typ in types:
            if typ not in ALL_RANDOMIZER_KEYS:
                raise TypeError(
                    f"Unsupported type {typ!r} in AnyChoice. "
                    f"Only types with registered randomizers are allowed."
                )

        # 2. Store choices
        self.choice = types

    def get_random_choise(self) -> Any:
        """
        Selects one type from the provided choices.

        Returns:
            One randomly selected type.
        """
        return random.choice(self.choice)

