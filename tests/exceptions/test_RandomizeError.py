import pytest
# Test tools
from simplibs.exception.testing import assert_exception_class
# Tested file
from simplibs.randomize.exceptions import RandomizeError


def test_randomize_error_contract(subtests) -> None:
    """
    Verify that RandomizeError meets all structural, inheritance,
    constructor, default fallback, and public API rules via assert_exception_class.
    """
    assert_exception_class(
        subtests,
        RandomizeError,
        verbose=False,
        deep_check=True
    )


def test_randomize_error_skip_locations() -> None:
    """
    Verify that _skip_locations is correctly configured on the class
    and reflected in the instantiated error.
    """
    err = RandomizeError(message="X")
    assert "simplibs/random" in err._skip_locations


def test_randomize_error_str_contains_error_name() -> None:
    """
    Verify that the error details and message/name propagate properly into str().
    """
    err = RandomizeError(message="Something failed")
    text = str(err)
    assert "Something failed" in text
    assert "RandomizeError" in text or "RANDOMIZE ERROR" in text