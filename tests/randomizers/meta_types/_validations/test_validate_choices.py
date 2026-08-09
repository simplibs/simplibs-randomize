import pytest
from typing import Any
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.meta_types._validations import validate_choices
# Exception
from simplibs.randomize.exceptions import RandomizeError


# ---------------------------------------------------------
# 1) Test for happy path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "valid_choices",
    [
        (),             # Empty choices trigger early return
        (int,),         # Registered default type
        (int, str),     # Multiple registered types
    ],
)
def test_valid_choices(subtests, valid_choices) -> None:
    """Test happy path for empty choices or globally registered types."""

    assert_function_valid_input(
        subtests,
        validate_choices,
        valid_params=(valid_choices,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "invalid_choices",
    [
        (type("UnregisteredType1", (), {}),),
        (type("UnregisteredType2", (), {}), type("UnregisteredType3", (), {})),
    ],
)
def test_invalid_choices(subtests, invalid_choices) -> None:
    """Test that unregistered candidate types raise RandomizeError with correct translated messages."""

    assert_exception_function(
        subtests,
        validate_choices,

        invalid_params=(invalid_choices,),
        exception_type=RandomizeError,

        error_name="UNSUPPORTED CHOICE TYPES",
        label="choices",
        value=invalid_choices,
        problem=(
            "The provided choices contain unsupported types for Any.",
            f"Unsupported items: {invalid_choices!r}.",
        ),
        expected="Registered types in global scope.",
        how_to_fix=(
            "For Any, you can only specify choices using defined types.",
            "You can register them globally as: USER_RANDOMIZERS.add(MyLocalType, my_randomizer).",
            "Alternatively, if you are using a local registry, use its instance methods",
            "instead of global registry functions, which will automatically include your defined items.",
            "You can also suppress validation if you are certain about the values.",
            "Example: randomize_any(MyLocalType, validate=False)",
        ),
        context="Validation of candidate types in randomize_any().",
        exception=TypeError,

        verbose=False
    )