from typing import Annotated, Any, Optional

import pytest
from simplibs.randomize.tools import unwrap_annotated

CASES = [
    (Annotated[int, "meta"], int),
    (Annotated[list[int], "meta", 1], list[int]),
    (Annotated[Annotated[int, "inner"], "outer"], int),
    (Annotated[Optional[int], "meta"], Optional[int]),
    (Annotated[None, "meta"], type(None)),
    (Annotated[tuple[int, str], "meta"], tuple[int, str]),
]
IDS = ["simple", "generic-more-metadata", "nested", "optional", "none", "tuple"]


@pytest.mark.parametrize(("value_type", "expected"), CASES, ids=IDS)
def test_the_wrapped_type_is_returned(value_type: Any, expected: Any) -> None:
    assert unwrap_annotated(value_type) == expected


@pytest.mark.parametrize("value_type", [int, list[int], int | None, None, 5, "text", [int]], ids=["int", "generic", "union", "none", "instance", "string", "list"])
def test_everything_else_comes_back_unchanged(value_type: Any) -> None:
    assert unwrap_annotated(value_type) is value_type


def test_annotated_inside_a_generic_is_left_alone() -> None:
    value_type = list[Annotated[int, "meta"]]

    assert unwrap_annotated(value_type) is value_type
