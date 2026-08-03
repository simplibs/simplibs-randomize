# Outers
from ...classes.Randomizers import Randomizers

# 1. Privátní singleton instance (podtržítko naznačuje, že je vnitřní)
USER_RANDOMIZERS = Randomizers()

# 2. Pomocné funkce / aliasy na metody instance
add_randomizer = USER_RANDOMIZERS.add
remove_randomizer = USER_RANDOMIZERS.pop  # .pop() smaže a popřípadě vrátí hodnotu


# 3. Explicitní definice toho, co modul exportuje (čisté API)
__all__ = [
    "USER_RANDOMIZERS",
    "add_randomizer",
    "remove_randomizer",
]
