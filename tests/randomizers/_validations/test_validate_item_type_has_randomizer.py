from enum import Enum
from typing import Any

import pytest
from simplibs.exception.testing import assert_exception_function
from simplibs.randomize.exceptions import RandomizeError
from simplibs.randomize.randomizers._validations import validate_item_type_has_randomizer
from simplibs.randomize.registry import RANDOMIZERS, LocalRegistry


class Color(Enum):
    RED = 1


class NoRandomizer:
    pass


def test_a_type_without_a_randomizer_is_refused_with_the_not_found_error(subtests: Any) -> None:
    assert_exception_function(
        subtests,
        validate_item_type_has_randomizer,
        invalid_params=(NoRandomizer,),
        valid_params=(int,),
        exception_type=RandomizeError,
        error_name="RANDOMIZE_RESOLVE_NOT_FOUND_ERROR",
        verbose=False,
    )


@pytest.mark.parametrize(
    "item_type",
    [int, str, list[int], dict[str, int], tuple[int, str], int | None, Color],
    ids=["int", "str", "list", "dict", "tuple", "union", "enum"],
)
def test_a_type_with_a_default_randomizer_passes(item_type: Any) -> None:
    validate_item_type_has_randomizer(item_type)


def test_a_type_registered_by_the_user_passes() -> None:
    RANDOMIZERS[NoRandomizer] = lambda *_: 1

    validate_item_type_has_randomizer(NoRandomizer)


def test_a_type_registered_in_the_local_registry_passes_only_inside_it() -> None:
    with LocalRegistry() as registry:
        registry[NoRandomizer] = lambda *_: 1

        validate_item_type_has_randomizer(NoRandomizer)

    with pytest.raises(RandomizeError):
        validate_item_type_has_randomizer(NoRandomizer)
