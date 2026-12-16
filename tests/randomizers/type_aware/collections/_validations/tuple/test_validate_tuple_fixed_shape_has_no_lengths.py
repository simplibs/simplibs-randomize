from typing import Any

import pytest
from simplibs.exception.testing import assert_exception_function
from simplibs.randomize.exceptions import RandomizeError
from simplibs.randomize.randomizers.type_aware.collections._validations.tuple import validate_tuple_fixed_shape_has_no_lengths


@pytest.mark.parametrize("tuple_type", [tuple[int, str], tuple[()]], ids=["fixed", "empty"])
@pytest.mark.parametrize(
    ("min_length", "max_length"),
    [(1, None), (None, 3), (0, 0), (2, 4)],
    ids=["min-only", "max-only", "zeros", "both"],
)
def test_validate_tuple_fixed_shape_has_no_lengths_contract(
    subtests: Any, tuple_type: Any, min_length: Any, max_length: Any
) -> None:
    exc = assert_exception_function(
        subtests,
        validate_tuple_fixed_shape_has_no_lengths,
        invalid_params=(tuple_type, min_length, max_length),
        valid_params=(tuple_type, None, None),
        exception_type=RandomizeError,
        error_name="RANDOMIZE_TUPLE_LENGTH_NOT_ALLOWED_ERROR",
        label="min_length / max_length",
        value=(min_length, max_length),
        problem=(
            "The tuple_type has a fixed shape, so its length is given by the type itself.",
            f"min_length ({min_length!r}) and max_length ({max_length!r}) cannot be applied to it.",
        ),
        expected="No min_length and max_length for a fixed-shape tuple such as tuple[int, str].",
        how_to_fix=(
            "Remove min_length and max_length.",
            "Or use a variable-length tuple type: tuple[int, ...]",
            "Example: randomize_tuple(tuple[int, ...], min_length=2, max_length=4)",
        ),
        context=f"Validation of length parameters for tuple type {tuple_type!r} in randomize_tuple().",
        exception=ValueError,
        verbose=False,
    )

    assert isinstance(exc, ValueError)
