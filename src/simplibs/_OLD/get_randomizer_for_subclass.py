from typing import Any
# Outers
from ..dictionaries import SUBCLASSES_RANDOMIZERS

def get_randomizer_for_subclass(
    class_obj: Any = None,
) -> Any:

    if SUBCLASSES_RANDOMIZERS:
        if isinstance(class_obj, type):
            for base_type, randomizer in SUBCLASSES_RANDOMIZERS.items():
                if issubclass(class_obj, base_type):
                    return randomizer


    return None