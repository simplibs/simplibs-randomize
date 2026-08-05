import pytest

# Target
from src.simplibs.randomize.dictionaries.base_class.SubclassRandomizers import (
    SubclassRandomizers
)

# Validations used inside SubclassRandomizers
from src.simplibs.randomize.dictionaries.base_class._validations import (
    raise_subclass_key_is_not_a_type,
)


def test_subclass_randomizers_initial_empty():
    """
    Po vytvoření je registr prázdný.
    """
    r = SubclassRandomizers()
    assert len(r) == 0
    assert list(r) == []


def test_subclass_randomizers_setitem_valid_class_key():
    """
    Klíč musí být třída → validní vložení.
    """
    r = SubclassRandomizers()
    r[int] = lambda: 123

    assert len(r) == 1
    assert r[int]() == 123


def test_subclass_randomizers_setitem_invalid_key_not_class():
    """
    Klíč musí být type → jinak validační chyba raise_subclass_key_is_not_a_type.
    """
    r = SubclassRandomizers()

    with pytest.raises(Exception):
        r["not-a-class"] = lambda: 1


def test_subclass_randomizers_setitem_invalid_value_not_callable():
    """
    Hodnota musí být callable → jinak validační chyba z rodiče.
    """
    r = SubclassRandomizers()

    with pytest.raises(Exception):
        r[int] = 123  # není callable


def test_subclass_randomizers_search_exact_match():
    """
    search() vrací randomizér, pokud klíč přesně odpovídá typu.
    """
    r = SubclassRandomizers()
    r[int] = lambda: 999

    result = r.search(int)
    assert result() == 999


def test_subclass_randomizers_search_subclass_match():
    """
    search() vrací randomizér, pokud value_type je subclass registrovaného klíče.
    """

    class Base:
        pass

    class Child(Base):
        pass

    r = SubclassRandomizers()
    r[Base] = lambda: "OK"

    result = r.search(Child)
    assert result() == "OK"


def test_subclass_randomizers_search_no_match():
    """
    search() vrací None, pokud žádná nadtřída neodpovídá.
    """

    class A:
        pass

    class B:
        pass

    r = SubclassRandomizers()
    r[A] = lambda: 1

    assert r.search(B) is None


def test_subclass_randomizers_search_value_type_not_class():
    """
    Pokud value_type není třída → search() vrací None.
    """
    r = SubclassRandomizers()
    r[int] = lambda: 1

    assert r.search("not-a-class") is None


def test_subclass_randomizers_delitem():
    """
    __delitem__ odstraní položku.
    """
    r = SubclassRandomizers()
    r[int] = lambda: 1

    del r[int]
    assert int not in r
    assert len(r) == 0


def test_subclass_randomizers_iter():
    """
    __iter__ vrací iterátor přes klíče.
    """
    r = SubclassRandomizers()
    r[int] = lambda: 1
    r[str] = lambda: 2

    keys = list(iter(r))
    assert keys == [int, str]


def test_subclass_randomizers_repr():
    """
    __repr__ obsahuje název třídy a vnitřní dict.
    """
    r = SubclassRandomizers()
    r[int] = lambda: 1

    text = repr(r)
    assert "SubclassRandomizers" in text
    assert "int" in text
