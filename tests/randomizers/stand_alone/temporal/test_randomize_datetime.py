from datetime import date, datetime, timedelta, timezone
from typing import Any

import pytest
from simplibs.randomize.exceptions import RandomizeError
from simplibs.randomize.randomizers.stand_alone.temporal import randomize_datetime

UTC = timezone.utc
PLUS_TWO = timezone(timedelta(hours=2))


def test_the_defaults_give_a_naive_datetime_in_the_default_range() -> None:
    for _ in range(100):
        result = randomize_datetime()

        assert type(result) is datetime
        assert result.tzinfo is None
        assert datetime(2020, 1, 1) <= result <= datetime(2025, 12, 31)


def test_the_result_stays_in_a_custom_range() -> None:
    start = datetime(2023, 5, 1, 10)
    end = datetime(2023, 5, 1, 12)

    assert all(start <= randomize_datetime(start=start, end=end) <= end for _ in range(200))


def test_equal_bounds_give_exactly_that_moment() -> None:
    moment = datetime(2026, 6, 6, 12, 30, 15, 123)

    assert randomize_datetime(start=moment, end=moment) == moment


def test_whole_seconds_after_start_are_drawn_and_both_ends_are_reachable() -> None:
    start = datetime(2020, 1, 1)
    results = {randomize_datetime(start=start, end=datetime(2020, 1, 1, 0, 0, 2)) for _ in range(200)}

    assert results == {start, start + timedelta(seconds=1), start + timedelta(seconds=2)}


def test_the_microseconds_of_start_are_kept_for_ranges_of_seconds() -> None:
    results = {randomize_datetime(start=datetime(2020, 1, 1, 0, 0, 0, 7), end=datetime(2020, 1, 1, 0, 0, 3, 9)).microsecond for _ in range(100)}

    assert results == {7}


def test_a_range_shorter_than_a_second_is_drawn_in_microseconds() -> None:
    start = datetime(2020, 1, 1)
    results = {randomize_datetime(start=start, end=start + timedelta(microseconds=3)).microsecond for _ in range(200)}

    assert results == {0, 1, 2, 3}


def test_an_aware_range_gives_an_aware_datetime_with_the_zone_of_start() -> None:
    start = datetime(2020, 1, 1, tzinfo=PLUS_TWO)
    end = datetime(2020, 1, 2, tzinfo=PLUS_TWO)

    for _ in range(50):
        result = randomize_datetime(start=start, end=end)

        assert result.tzinfo is PLUS_TWO
        assert start <= result <= end


def test_aware_bounds_in_different_zones_are_compared_as_moments() -> None:
    start = datetime(2020, 1, 1, 12, tzinfo=UTC)
    end = datetime(2020, 1, 1, 15, tzinfo=PLUS_TWO)

    assert all(start <= randomize_datetime(start=start, end=end) <= end for _ in range(100))


@pytest.mark.parametrize(
    ("start", "end"),
    [
        (datetime(2020, 1, 1, tzinfo=UTC), datetime(2020, 1, 2)),
        (datetime(2020, 1, 1), datetime(2020, 1, 2, tzinfo=UTC)),
    ],
    ids=["aware-start", "aware-end"],
)
def test_one_naive_and_one_aware_bound_are_refused(start: datetime, end: datetime) -> None:
    with pytest.raises(RandomizeError) as caught:
        randomize_datetime(start=start, end=end)

    assert caught.value.error_name == "RANDOMIZE_DATETIME_TIMEZONE_MIX_ERROR"
    assert isinstance(caught.value, TypeError)


REFUSED = [
    ({"start": "2020-01-01 00:00:00"}, "RANDOMIZE_PARAM_TYPE_ERROR"),
    ({"end": None}, "RANDOMIZE_PARAM_TYPE_ERROR"),
    ({"end": date(2025, 12, 31)}, "RANDOMIZE_PARAM_TYPE_ERROR"),
    ({"start": datetime(2025, 1, 1), "end": datetime(2020, 1, 1)}, "RANDOMIZE_PARAM_RANGE_ERROR"),
]
REFUSED_IDS = ["start-str", "end-none", "end-date", "start-after-end"]


@pytest.mark.parametrize(("kwargs", "error_name"), REFUSED, ids=REFUSED_IDS)
def test_a_bad_argument_is_refused_with_the_right_error_name(kwargs: dict[str, Any], error_name: str) -> None:
    with pytest.raises(RandomizeError) as caught:
        randomize_datetime(**kwargs)

    assert caught.value.error_name == error_name


def test_the_arguments_are_keyword_only() -> None:
    with pytest.raises(TypeError):
        randomize_datetime(datetime(2020, 1, 1), datetime(2021, 1, 1))  # type: ignore[misc]
