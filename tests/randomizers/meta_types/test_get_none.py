# Target
from src.simplibs.randomize.randomizers.special.get_none import get_none


def test_get_none_returns_none():
    """
    Funkce get_none() musí vždy vrátit None.
    """
    result = get_none()
    assert result is None
