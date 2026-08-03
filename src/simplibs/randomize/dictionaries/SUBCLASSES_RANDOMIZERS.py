# Inners
from .base_class import SubclassRandomizers


# ---------------------------------------------------------
# Singleton instance registru pro subclass hledání
# ---------------------------------------------------------
SUBCLASSES_RANDOMIZERS = SubclassRandomizers()

# ---------------------------------------------------------
# Funkce pro přidávání položek
# ---------------------------------------------------------
add_subclass_randomizer = SUBCLASSES_RANDOMIZERS.add
add_subclass_randomizers = SUBCLASSES_RANDOMIZERS.add_many

# ---------------------------------------------------------
# Funkce pro mazání položek
# ---------------------------------------------------------
remove_subclass_randomizer = SUBCLASSES_RANDOMIZERS.remove
remove_subclass_randomizers = SUBCLASSES_RANDOMIZERS.remove_many

# ---------------------------------------------------------
# Funkce pro hledání v registru
# ---------------------------------------------------------
search_subclass_randomizer = SUBCLASSES_RANDOMIZERS.search


__all__ = [
    "SUBCLASSES_RANDOMIZERS",
    "add_subclass_randomizer",
    "add_subclass_randomizers",
    "remove_subclass_randomizer",
    "remove_subclass_randomizers",
    "search_subclass_randomizer"
]