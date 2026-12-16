import pytest
from simplibs.randomize.randomizers.stand_alone.primitives._tools import get_grid_bounds

CASES = [
    # (lower ratio, upper ratio, scale, expected first, expected last)
    ((1, 10), (1, 2), 10, 1, 5),
    ((0, 1), (1000, 1), 100, 0, 100000),
    ((3, 1), (7, 1), 1, 3, 7),
    ((-2, 100), (2, 100), 100, -2, 2),
    ((1, 3), (2, 3), 3, 1, 2),
    ((1, 3), (2, 3), 1, 1, 0),
    ((1, 1000), (4, 1000), 100, 1, 0),
    ((-1, 4), (-3, 20), 10, -2, -2),
    ((-1, 4), (1, 4), 10, -2, 2),
    ((5, 10), (5, 10), 10, 5, 5),
    ((5, 10), (5, 10), 1, 1, 0),
    ((10**400, 1), (10**400, 1), 1, 10**400, 10**400),
]
IDS = [
    "tenth-to-half", "default-range", "whole-numbers", "around-zero", "thirds", "thirds-whole-steps", "narrow-range", "negative-range", "symmetric-quarter",
    "single-point-on-grid", "single-point-off-grid", "huge-int",
]


@pytest.mark.parametrize(("lower", "upper", "scale", "first", "last"), CASES, ids=IDS)
def test_the_first_and_last_grid_point_inside_the_range(lower: tuple[int, int], upper: tuple[int, int], scale: int, first: int, last: int) -> None:
    assert get_grid_bounds(lower, upper, scale) == (first, last)


def test_an_empty_grid_has_the_first_point_after_the_last() -> None:
    first, last = get_grid_bounds((1, 1000), (4, 1000), 100)

    assert first > last
