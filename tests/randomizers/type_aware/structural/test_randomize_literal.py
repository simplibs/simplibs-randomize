import random
import pytest
from typing import Any, Literal, get_args

# Target
from src.simplibs.randomize.randomizers.type_aware.special.randomize_literal import (
    randomize_literal
)


def test_randomize_literal_fallback_literal():
    """
    Pokud literal_type je Literal → randomize_literal vrací None.
    """
    assert randomize_literal(Literal) is None


def test_randomize_literal_fallback_any():
    """
    Pokud literal_type je Any → randomize_literal vrací None.
    """
    assert randomize_literal(Any) is None


def test_randomize_literal_invalid_not_literal():
    """
    literal_type musí být Literal → jinak validační chyba.
    """
    with pytest.raises(Exception):
        randomize_literal(int)


def test_randomize_literal_invalid_empty_args():
    """
    Literal bez hodnot → validační chyba.
    """
    with pytest.raises(Exception):
        randomize_literal(Literal[()])  # prázdné args


def test_randomize_literal_simple():
    """
    Literal['A', 'B', 'C'] → musí vrátit jednu z hodnot.
    """
    result = randomize_literal(Literal["A", "B", "C"])
    assert result in ("A", "B", "C")


def test_randomize_literal_random_behavior_is_consistent():
    """
    Mock random.choice → deterministické chování.
    """
    original_choice = random.choice

    try:
        random.choice = lambda seq: seq[0]  # vždy vybere první hodnotu

        result = randomize_literal(Literal["X", "Y", "Z"])
        assert result == "X"

    finally:
        random.choice = original_choice


def test_randomize_literal_value_type_name_injected():
    """
    Dekorátor value_type_name musí doplnit literal_type do kwargs.
    """

    @value_type_name("literal_type")
    def fake_randomizer(*, literal_type):
        return literal_type

    # monkeypatch registr
    from src.simplibs.randomize.dictionaries import GLOBAL_RANDOMIZERS
    GLOBAL_RANDOMIZERS.clear()
    GLOBAL_RANDOMIZERS[str] = fake_randomizer

    # Literal[str] → použije fake_randomizer
    result = randomize_literal(Literal[str])
    assert result is Literal[str]
