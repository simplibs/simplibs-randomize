import random
import pytest
from pathlib import Path

# Target
from src.simplibs.randomize.randomizers.stand_alone.special.randomize_path import (
    randomize_path
)


def test_randomize_path_default_values():
    """
    Defaultní hodnoty:
    directory = '/tmp'
    extension = '.txt'
    name_length = 10
    """
    result = randomize_path()
    assert isinstance(result, Path)
    assert str(result).startswith("/tmp/")
    assert str(result).endswith(".txt")
    assert len(result.stem) == 10  # jméno bez přípony


def test_randomize_path_custom_directory_str():
    """
    directory může být str.
    """
    result = randomize_path(directory="/var/log")
    assert str(result).startswith("/var/log/")


def test_randomize_path_custom_directory_path():
    """
    directory může být Path.
    """
    result = randomize_path(directory=Path("/home/user"))
    assert str(result).startswith("/home/user/")


def test_randomize_path_custom_extension():
    """
    extension musí být str začínající tečkou.
    """
    result = randomize_path(extension=".data")
    assert str(result).endswith(".data")


def test_randomize_path_custom_name_length():
    """
    name_length určuje délku náhodného jména.
    """
    result = randomize_path(name_length=7)
    assert len(result.stem) == 7


def test_randomize_path_invalid_directory_type():
    """
    directory musí být str nebo Path.
    """
    with pytest.raises(Exception):
        randomize_path(directory=123)


def test_randomize_path_invalid_extension_type():
    """
    extension musí být str.
    """
    with pytest.raises(Exception):
        randomize_path(extension=123)


def test_randomize_path_invalid_extension_missing_dot():
    """
    extension musí začínat tečkou.
    """
    with pytest.raises(Exception):
        randomize_path(extension="txt")


def test_randomize_path_invalid_name_length_type():
    """
    name_length musí být int.
    """
    with pytest.raises(Exception):
        randomize_path(name_length="10")


def test_randomize_path_invalid_name_length_non_positive():
    """
    name_length musí být > 0.
    """
    with pytest.raises(Exception):
        randomize_path(name_length=0)


def test_randomize_path_random_behavior_is_consistent():
    """
    Mock random.choices → deterministické chování.
    """
    original_choices = random.choices

    try:
        # choices vrátí přesně 5× 'x'
        random.choices = lambda alphabet, k: ["x"] * k

        result = randomize_path(directory="/tmp", extension=".log", name_length=5)
        assert str(result) == "/tmp/xxxxx.log"

    finally:
        random.choices = original_choices
