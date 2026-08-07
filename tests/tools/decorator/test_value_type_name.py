import pytest

# Target
from simplibs.randomize.tools.decorator.value_type_name import value_type_name

# Validation used inside decorator
from simplibs.randomize.tools.decorator._validations.raise_param_name_is_not_str import (
    raise_param_name_is_not_str
)


def test_value_type_name_adds_attribute():
    """
    Dekorátor musí přidat atribut _value_type_name na dekorovanou funkci.
    """
    @value_type_name("dict_type")
    def func():
        return "OK"

    assert hasattr(func, "_value_type_name")
    assert func._value_type_name == "dict_type"


def test_value_type_name_with_different_param():
    """
    Dekorátor musí fungovat s libovolným názvem parametru (pokud je str).
    """
    @value_type_name("my_param")
    def func():
        return 123

    assert func._value_type_name == "my_param"


def test_value_type_name_invalid_param_type():
    """
    Pokud param_name není str → musí vyvolat validační chybu.
    """
    with pytest.raises(Exception):
        @value_type_name(123)  # není str
        def func():
            pass


def test_value_type_name_does_not_modify_function_behavior():
    """
    Dekorátor nesmí měnit chování funkce — jen přidává atribut.
    """
    @value_type_name("x")
    def func(a, b):
        return a + b

    assert func(2, 3) == 5


def test_value_type_name_multiple_functions_independent():
    """
    Každá dekorovaná funkce musí mít svůj vlastní atribut.
    """
    @value_type_name("first")
    def f1():
        return 1

    @value_type_name("second")
    def f2():
        return 2

    assert f1._value_type_name == "first"
    assert f2._value_type_name == "second"
    assert f1() == 1
    assert f2() == 2


def test_value_type_name_attribute_overwrite():
    """
    Pokud funkce už má atribut _value_type_name, dekorátor ho přepíše.
    """
    def func():
        return "OK"

    func._value_type_name = "OLD"

    decorated = value_type_name("NEW")(func)

    assert decorated._value_type_name == "NEW"
