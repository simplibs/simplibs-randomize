import random
from datetime import datetime, timedelta
# Inners
from ._validations.common_date_datetime import (
    validate_start_is_datetime,
    validate_end_is_datetime,
    validate_start_le_end,
)
from ._validations.datetime import validate_start_end_same_awareness


def randomize_datetime(
    *,
    start: datetime = datetime(2020, 1, 1),
    end: datetime = datetime(2025, 12, 31),
) -> datetime:
    """
    Generates a random datetime within a specified range.

    Args:
        start: Earliest allowable timestamp (inclusive).
            Defaults to datetime(2020, 1, 1).
        end: Latest allowable timestamp (inclusive).
            Defaults to datetime(2025, 12, 31).

    Returns:
        Random datetime object from the interval [start, end].
    """

    # 1. Validations
    if not (
        type(start) is datetime
        and type(end) is datetime
        and (start.utcoffset() is None) == (end.utcoffset() is None)
        and start <= end
    ):
        validate_start_is_datetime(start, "datetime")
        validate_end_is_datetime(end, "datetime")
        validate_start_end_same_awareness(start, end)
        validate_start_le_end(start, end, "datetime")

    # 2. Calculation
    span = end - start
    whole_seconds = span // timedelta(seconds=1)

    # Whole seconds after start; a range shorter than a second is drawn in microseconds
    if whole_seconds >= 1:
        return start + timedelta(seconds=random.randint(0, whole_seconds))

    return start + timedelta(microseconds=random.randint(0, span // timedelta(microseconds=1)))


_DESIGN_NOTES = """
# randomize_datetime

## Conceptual Overview
- Type: `datetime.datetime` (Timestamp / Date and Time).
- Purpose: Combines calendar date and time of day down to microsecond resolution.
- Use Case: Used for event timestamps, transaction logs, session creation times, 
  audit trails, and scheduled job testing.

## Purpose & Architecture
`randomize_datetime` is a temporal stand-alone randomizer designed to generate 
bounded timestamps uniformly distributed across a second-level resolution interval.

## Design & Implementation Details
- Fast-path Validation: Verifies that both bounds are strictly `datetime` instances, that both are naive or both
  timezone-aware (checked before the comparison, which would otherwise raise a bare `TypeError`), and that `start <= end`.
- Second-Level Precision Engine: Calculates the number of whole seconds between the bounds with an exact integer division
  (`span // timedelta(seconds=1)`), generates a random integer offset within `[0, whole_seconds]`,
  and offsets `start` using `timedelta(seconds=...)`. The result is never after `end`. Microseconds of `start` are kept.
- Sub-Second Ranges: When the bounds are less than one second apart, the offset is drawn in microseconds instead, so such a range
  no longer returns `start` every time. Ordinary ranges keep the clean whole-second values (`12:00:00`, not `12:00:00.483921`).

## Default Values & Edge Cases
- Default: `start = datetime(2020, 1, 1)`, `end = datetime(2025, 12, 31)`.
- Equal Bounds (`start == end`): Always returns `start`.
- Naive vs. Aware: Designed for naive `datetime` instances by default. Timezone-aware bounds work too, but both must be aware;
  mixing the two raises `RANDOMIZE_DATETIME_TIMEZONE_MIX_ERROR`.
"""