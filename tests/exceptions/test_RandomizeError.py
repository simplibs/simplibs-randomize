import pytest

# Target
from src.simplibs.randomize.exceptions import RandomizeError

# SimpleException testing tools
from simplibs.exception.testing import assert_exception_class


def test_randomize_error_contract(subtests):
    """
    Kompletní audit výjimky pomocí SimpleException testing pipeline.
    Ověří:
    - dědičnost
    - class defaults
    - konstruktor
    - public API
    """
    assert_exception_class(
        subtests,
        RandomizeError,
        verbose=False,        # tichý režim (doporučeno pro CI)
        deep_check=True       # plný audit
    )


def test_randomize_error_skip_locations():
    """
    Ověří, že _skip_locations je správně nastaveno a že se promítá do instance.
    """
    err = RandomizeError(message="X")
    assert "simplibs/random" in err.skip_locations


def test_randomize_error_str_contains_error_name():
    """
    Ověří, že error_name se propisuje do str() výstupu.
    """
    err = RandomizeError(message="Something failed")
    text = str(err)
    assert "Something failed" in text
    assert "RandomizeError" in text or "RANDOMIZE ERROR" in text
