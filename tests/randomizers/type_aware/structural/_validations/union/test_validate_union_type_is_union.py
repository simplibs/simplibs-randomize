import pytest
from typing import Any, Union
from types import UnionType
# Test tools
from simplibs.exception.testing import (
    assert_function_valid_input,
    assert_exception_function,
)
# Tested file
from simplibs.randomize.randomizers.type_aware.structural._validations.union import (
    validate_union_type_is_union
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
        validate_union_type_is_union,
        valid_params=(union_type,),
        verbose=False
    )


# ---------------------------------------------------------
# 2) Test for negative path
# ---------------------------------------------------------

@pytest.mark.parametrize(
    "union_type",
    [
        int,
        str,
        list[str],
        dict[str, int],
        123,
    ],
)
def test_invalid_values(subtests: Any, union_type: Any) -> None:
    assert_exception_function(
        subtests,
        validate_union_type_is_union,

        invalid_params=(union_type,),
        exception_type=RandomizeError,

        error_name="RANDOMIZE_TYPE_ORIGIN_ERROR",
        label="union_type",
        value=union_type,
        problem="The union_type is not a Union type.",
        expected="A Union type such as int | str.",
        how_to_fix=(
            "Ensure that you pass a Union type.",
            "Example: randomize_union(int | str)",
        ),
        context="Validation of union_type origin in randomize_union().",
        exception=TypeError,

        verbose=False
    )