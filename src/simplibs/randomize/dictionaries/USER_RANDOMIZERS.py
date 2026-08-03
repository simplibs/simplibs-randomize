# Inners
from .base_class import RandomizerBase


# ---------------------------------------------------------
# Singleton instance uživatelského registru
# ---------------------------------------------------------
USER_RANDOMIZERS = RandomizerBase()

# ---------------------------------------------------------
# Funkce pro přidávání položek
# ---------------------------------------------------------
add_randomizer = USER_RANDOMIZERS.add
add_randomizers = USER_RANDOMIZERS.add_many

# ---------------------------------------------------------
# Funkce pro mazání položek
# ---------------------------------------------------------
remove_randomizer = USER_RANDOMIZERS.remove
remove_randomizers = USER_RANDOMIZERS.remove_many


__all__ = [
    "USER_RANDOMIZERS",
    "add_randomizer",
    "add_randomizers",
    "remove_randomizer",
    "remove_randomizers",
]