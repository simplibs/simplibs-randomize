import random
from datetime import datetime, timedelta
# Inners
from ._validations.common_date_datetime import (
    validate_start_is_datetime,
    validate_end_is_datetime,
    validate_start_le_end,
)


def randomize_datetime(
    *,
    start: datetime = datetime(2020, 1, 1),
    end: datetime = datetime(2025, 12, 31),
) -> datetime:
    """
    Generates a random datetime within a specified range.

    Parameters:
        start (datetime, optional):
            Earliest allowable timestamp (inclusive).
            Defaults to datetime(2020, 1, 1).
        end (datetime, optional):
            Latest allowable timestamp (inclusive).
            Defaults to datetime(2025, 12, 31).

    Returns:
        datetime:
            Random datetime object from the interval [start, end].
    """

    # 1. Validations
    if not (
        type(start) is datetime
        and type(end) is datetime
        and start <= end
    ):
        validate_start_is_datetime(start, "datetime")
        validate_end_is_datetime(end, "datetime")
        validate_start_le_end(start, end, "datetime")

    # 2. Calculation
    total_seconds = int((end - start).total_seconds())
    return start + timedelta(seconds=random.randint(0, total_seconds))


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
- Fast-path Validation: Verifies that both bounds are strictly `datetime` instances 
  and satisfy `start <= end`.
- Second-Level Precision Engine: Calculates total difference in seconds via 
  `.total_seconds()`, generates a random integer offset within `[0, total_seconds]`, 
  and offsets `start` using `timedelta(seconds=...)`.

## Default Values & Edge Cases
- Default: `start = datetime(2020, 1, 1)`, `end = datetime(2025, 12, 31)`.
- Equal Bounds (`start == end`): Always returns `start`.
- Naive vs. Aware: Designed for naive `datetime` instances by default.
"""