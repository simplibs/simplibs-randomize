from typing import Any

import pytest
from simplibs.exception.testing import assert_exception_function
from simplibs.randomize.exceptions import RandomizeError
from simplibs.randomize.randomizers.type_aware.collections._validations import raise_min_length_not_reached


@pytest.mark.parametrize("type_name", ["set", "dict"])
@pytest.mark.parametrize(
    ("value_type", "min_length", "reached_length", "max_attempts"),
    [(set[bool], 3, 2, 50), (set[int], 500, 0, 0), (set[str], 1, 0, 7)],
    ids=["two-of-three", "nothing-reached", "small-attempts"],
)
def test_raise_min_length_not_reached_contract(
    subtests: Any, type_name: str, value_type: Any, min_length: int, reached_length: int, max_attempts: int
) -> None:
    func_name = f"randomize_{type_name}"

    exc = assert_exception_function(
        subtests,
        raise_min_length_not_reached,
        invalid_params=(type_name, value_type, min_length, reached_length, max_attempts),
        exception_type=RandomizeError,
        error_name="RANDOMIZE_COLLECTION_MIN_LENGTH_ERROR",
        label="min_length",
        value=min_length,
        problem=(
            f"Only {reached_length} unique item(s) could be generated, but min_length is {min_length}.",
            f"Generation stopped after more than {max_attempts} consecutive duplicate draws.",
        ),
        expected=f"A min_length that the item type of {value_type!r} can satisfy with unique values.",
        how_to_fix=(
            "Lower min_length.",
            "Or use an item type with more distinct values (e.g. int instead of bool).",
            f"Or raise max_attempts if the type has enough values but they repeat often: {func_name}(..., max_attempts=500)",
        ),
        context=f"Unique item generation in {func_name}().",
        exception=ValueError,
        verbose=False,
    )

    assert isinstance(exc, ValueError)
