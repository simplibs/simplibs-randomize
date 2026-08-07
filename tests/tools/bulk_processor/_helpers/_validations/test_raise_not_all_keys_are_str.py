import pytest
from typing import Any
# Test tools
from simplibs.exception.testing import assert_exception_function
# Tested file
from simplibs.randomize.tools.bulk_processor._helpers._validations import (
    raise_not_all_keys_are_str
)
# Exception
from simplibs.randomize.exceptions import RandomizeError


# ---------------------------------------------------------
# Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "item, invalid_keys_str",
    [
        ((int, {1: "one", "valid": 2}), "'1' (int)"),
        ((str, {True: "bool_key", None: "none_key"}), "'True' (bool), 'None' (NoneType)"),
    ],
)
def test_raise_not_all_keys_are_str(subtests, item, invalid_keys_str) -> None:
    """Test that raise_not_all_keys_are_str raises RandomizeError with expected attributes."""

    assert_exception_function(
        subtests,
        raise_not_all_keys_are_str,

        invalid_params=(item,),
        exception_type=RandomizeError,

        error_name="INVALID KWARGS KEY TYPE IN BULK SPECIFICATION",
        label="item",
        value=item,
        problem=(
            f"Keyword argument dictionary contains non-string keys: [{invalid_keys_str}]. "
            "Python keyword arguments (**kwargs) strictly require all keys to be strings."
        ),
        expected="A dictionary or Mapping with exclusively string keys representing keyword parameters.",
        how_to_fix=(
            "If you intended to pass keyword arguments (**kwargs) for the randomizer:",
            "  -> Ensure all dictionary keys are string names. Example: (int, {\"min_value\": 10, \"max_value\": 50})",
            "If you intended to generate/fetch a literal tuple containing a dictionary:",
            "  -> Pass the type or structure directly without the 2-element (type, dict) collision shape.",
            "     Example: tuple or (int, dict)",
        ),
        context="Validation of keyword argument parameters inside bulk randomization item configuration.",
        exception=TypeError,

        verbose=False
    )