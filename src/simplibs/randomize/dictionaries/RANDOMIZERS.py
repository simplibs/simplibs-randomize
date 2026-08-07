from .base_class.RandomizersRegistry import RandomizersRegistry

# ---------------------------------------------------------
# Singleton Instance of the User Registry
# ---------------------------------------------------------
GLOBAL_RANDOMIZERS = RandomizersRegistry()

# ---------------------------------------------------------
# Exported Functions for Adding Entries
# ---------------------------------------------------------
add_randomizer = GLOBAL_RANDOMIZERS.add
add_randomizers = GLOBAL_RANDOMIZERS.add_many

# ---------------------------------------------------------
# Exported Functions for Removing Entries
# ---------------------------------------------------------
remove_randomizer = GLOBAL_RANDOMIZERS.remove
remove_randomizers = GLOBAL_RANDOMIZERS.remove_many
reset_randomizers = GLOBAL_RANDOMIZERS.reset

# ---------------------------------------------------------
# Exported Functions for Subclass Search
# ---------------------------------------------------------
subclass_search = GLOBAL_RANDOMIZERS.subclass_search


from collections.abc import Iterable, Mapping
from typing import Any, TypeVar

from .base_class.RandomizersRegistry import RandomizersRegistry


K = TypeVar("K")
V = TypeVar("V")


GLOBAL_RANDOMIZERS = RandomizersRegistry()


def add_randomizer(
    key: K,
    value: V,
) -> None:
    """Registers a custom randomizer in the global registry.

    Args:
        key:
            Data type or lookup key associated with the randomizer.

        value:
            Randomizer callable.

    Returns:
        None.
    """
    GLOBAL_RANDOMIZERS[key] = value


def add_randomizers(
    mapping: Mapping[K, V],
) -> None:
    """Registers multiple custom randomizers.

    Args:
        mapping:
            Mapping containing keys and randomizer callables.

    Returns:
        None.
    """
    GLOBAL_RANDOMIZERS.update(mapping)


def remove_randomizer(
    key: K,
) -> V | None:
    """Removes a custom randomizer from the global registry.

    Only user-defined overrides are removed.
    Default randomizers remain untouched.

    Args:
        key:
            Data type or lookup key to remove.

    Returns:
        Removed randomizer or None if no custom override exists.
    """
    if key not in GLOBAL_RANDOMIZERS._user_randomizers:
        return None

    value = GLOBAL_RANDOMIZERS._user_randomizers.pop(key)

    GLOBAL_RANDOMIZERS._subclass_index.pop(key, None)

    return value


def remove_randomizers(
    keys: Iterable[K],
) -> None:
    """Removes multiple custom randomizers.

    Args:
        keys:
            Iterable of keys to remove.

    Returns:
        None.
    """
    for key in keys:
        remove_randomizer(key)


def reset_randomizers() -> None:
    """Removes all custom randomizer overrides.

    Default randomizers are preserved.
    """
    GLOBAL_RANDOMIZERS.clear()


def subclass_search(
    value_type: Any,
) -> V | None:
    """Finds a randomizer registered for a subclass.

    Args:
        value_type:
            Type to search for.

    Returns:
        Matching randomizer or None.
    """
    return GLOBAL_RANDOMIZERS.subclass_search(value_type)