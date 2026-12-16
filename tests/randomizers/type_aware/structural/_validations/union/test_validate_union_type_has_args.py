import pytest
from typing import Any, Union
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.type_aware.structural._validations.union import (
    validate_union_type_has_args
)
# Exception
from simplibs.randomize.exceptions import RandomizeError


# ---------------------------------------------------------
# 1) Test for happy path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "union_type",
    [
        int | str,
        Union[int, str],
        int | None,
    ],
)
def test_valid_values(subtests: Any, union_type: Any) -> None:
    assert_function_valid_input(
        subtests,
        validate_union_type_has_args,
        valid_params=(union_type,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "union_type",
    [
        Union,
    ],
)
def test_invalid_values(subtests: Any, union_type: Any) -> None:
    assert_exception_function(
        subtests,
        validate_union_type_has_args,

        invalid_params=(union_type,),
        exception_type=RandomizeError,

        error_name="RANDOMIZE_UNION_EMPTY_ERROR",
        label="union_type",
        value=union_type,
        problem="The union_type does not define any type arguments.",
        expected="A Union with at least one type.",
        how_to_fix=(
            "Provide a Union type with one or more types.",
            "Example: int | str",
        ),
        context="Validation of union_type argument count in randomize_union().",
        exception=ValueError,

        verbose=False
    )