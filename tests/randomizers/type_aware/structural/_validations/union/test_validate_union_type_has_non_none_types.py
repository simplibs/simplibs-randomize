import pytest
from typing import Any, Union
from types import NoneType

# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.type_aware.structural._validations.union import (
    validate_union_type_has_non_none_types
)
# Exception
from simplibs.randomize.exceptions import RandomizeError


# ---------------------------------------------------------
# 1) Test for happy path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "union_type",
    [
        int | None,
        Union[str, None],
        int | str,
    ],
)
def test_valid_values(subtests, union_type) -> None:
    """Test happy path when union_type contains at least one non-None type."""

    assert_function_valid_input(
        subtests,
        validate_union_type_has_non_none_types,
        valid_params=(union_type,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "union_type",
    [
        NoneType | None,
        Union[NoneType, None],
    ],
)
def test_invalid_values(subtests, union_type) -> None:
    """Test that union_type containing only None raises RandomizeError."""

    assert_exception_function(
        subtests,
        validate_union_type_has_non_none_types,

        invalid_params=(union_type,),
        exception_type=RandomizeError,

        error_name="NO GENERATABLE TYPES",
        label="union_type",
        value=union_type,
        problem="The union_type contains only None.",
        expected="A Union with at least one non-None type.",
        how_to_fix=(
            "Add at least one generatable type to the Union.",
            "Example: int | None",
        ),
        context="Validation of union_type generatable types in randomize_union().",
        exception=ValueError,

        verbose=False
    )