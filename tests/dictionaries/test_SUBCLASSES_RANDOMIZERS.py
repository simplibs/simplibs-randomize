import pytest

# Target
from src.simplibs.randomize.dictionaries import (
    SUBCLASSES_RANDOMIZERS,
    add_subclass_randomizer,
    add_subclass_randomizers,
    remove_subclass_randomizer,
    remove_subclass_randomizers,
    search_subclass_randomizer,
)

from src.simplibs.randomize.dictionaries.base_class.SubclassRandomizers import (
    SubclassRandomizers
)


def test_subclass_randomizers_is_singleton():
    """
    SUBCLASSES_RANDOMIZERS musí být jediná instance SubclassRandomizers.
    """
    assert isinstance(SUBCLASSES_RANDOMIZERS, SubclassRandomizers)


def test_add_subclass_randomizer_alias():
    """
    add_subclass_randomizer musí přidat položku do SUBCLASSES_RANDOMIZERS.
    """
    SUBCLASSES_RANDOMIZERS.clear()

    add_subclass_randomizer(int, lambda: 123)
    assert SUBCLASSES_RANDOMIZERS[int]() == 123


def test_add_subclass_randomizers_alias():
    """
    add_subclass_randomizers musí přidat více položek najednou.
    """
    SUBCLASSES_RANDOMIZERS.clear()

    add_subclass_randomizers({
        int: lambda: 1,
        str: lambda: 2,
    })

    assert SUBCLASSES_RANDOMIZERS[int]() == 1
    assert SUBCLASSES_RANDOMIZERS[str]() == 2


def test_remove_subclass_randomizer_alias_existing():
    """
    remove_subclass_randomizer musí odstranit položku a vrátit původní hodnotu.
    """
    SUBCLASSES_RANDOMIZERS.clear()

    SUBCLASSES_RANDOMIZERS[int] = lambda: 99
    removed = remove_subclass_randomizer(int)

    assert removed() == 99
    assert int not in SUBCLASSES_RANDOMIZERS


def test_remove_subclass_randomizer_alias_missing():
    """
    remove_subclass_randomizer musí vrátit None, pokud klíč neexistuje.
    """
    SUBCLASSES_RANDOMIZERS.clear()

    assert remove_subclass_randomizer(float) is None


def test_remove_subclass_randomizers_alias():
    """
    remove_subclass_randomizers musí odstranit více klíčů najednou.
    """
    SUBCLASSES_RANDOMIZERS.clear()

    SUBCLASSES_RANDOMIZERS[int] = lambda: 1
    SUBCLASSES_RANDOMIZERS[str] = lambda: 2

    remove_subclass_randomizers([int, "missing", str])

    assert len(SUBCLASSES_RANDOMIZERS) == 0
    assert list(SUBCLASSES_RANDOMIZERS) == []


def test_search_subclass_randomizer_alias():
    """
    search_subclass_randomizer musí vrátit randomizér podle dědičnosti.
    """

    class Base:
        pass

    class Child(Base):
        pass

    SUBCLASSES_RANDOMIZERS.clear()
    SUBCLASSES_RANDOMIZERS[Base] = lambda: "OK"

    result = search_subclass_randomizer(Child)
    assert result() == "OK"
