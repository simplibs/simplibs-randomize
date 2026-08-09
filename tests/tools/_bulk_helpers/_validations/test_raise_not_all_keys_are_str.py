import pytest
from typing import Any
# Test tools
from simplibs.exception.testing import (
    assert_exception_function,
)
# Tested file
from simplibs.randomize.tools._bulk_helpers._validations.raise_not_all_keys_are_str import raise_not_all_keys_are_str
# Exception
from simplibs.randomize.exceptions import RandomizeError


# ---------------------------------------------------------
# Test for negative path (raises exception directly)
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "item, expected_invalid_keys_str",
    [
        (
            (int, {123: 10, "max_value": 50}),
            "'123' (int)",
        ),
        (
            (str, {"min": 1, True: 5}),
            "'True' (bool)",
        ),
        (
            ("some_type", {1: "a", None: "b"}),
            "'1' (int), 'None' (NoneType)",
        ),
        (
            "not_a_tuple_structure",
            "unknown non-string keys",
        ),
    ],
)
def test_raise_not_all_keys_are_str(subtests, item, expected_invalid_keys_str) -> None:
    """Test that bulk specifications with non-string kwargs keys raise RandomizeError with accurate diagnostics."""

    assert_exception_function(
        subtests,
        raise_not_all_keys_are_str,

        invalid_params=(item,),
        exception_type=RandomizeError,

        error_name="INVALID KWARGS KEY TYPE IN BULK SPECIFICATION",
        label="item",
        value=item,
        problem=(
            f"Keyword argument dictionary contains non-string keys: [{expected_invalid_keys_str}]. "
            "Python keyword arguments (**kwargs) strictly require all keys to be strings."
        ),
        expected="A dictionary or Mapping with exclusively string keys representing keyword parameters.",
        how_to_fix=(
            "If you intended to pass keyword arguments (**kwargs) for the randomizer:",
            '  -> Ensure all dictionary keys are string names. Example: (int, {"min_value": 10, "max_value": 50})',
            "If you intended to generate/fetch a literal tuple containing a dictionary:",
            "  -> Pass the type or structure directly without the 2-element (type, dict) collision shape.",
            "     Example: tuple or (int, dict)",
        ),
        context="Validation of keyword argument parameters inside bulk randomization item configuration.",
        exception=TypeError,

        verbose=False
    )