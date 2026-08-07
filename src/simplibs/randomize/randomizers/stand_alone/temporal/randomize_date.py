import random
from datetime import date, timedelta
# Inners
from ._validations.common_date_datetime import (
    validate_start_is_date,
    validate_end_is_date,
    validate_start_le_end,
)


def randomize_date(
    *,
    start: date = date(2020, 1, 1),
    end: date = date(2025, 12, 31),
) -> date:
    """
    Generates a random calendar date within a specified range.

    Parameters:
        start (date, optional):
            Earliest allowable date (inclusive).
            Defaults to date(2020, 1, 1).
        end (date, optional):
            Latest allowable date (inclusive).
            Defaults to date(2025, 12, 31).

    Returns:
        date:
            Random date object from the interval [start, end].
    """

    # 1. Validations
    if not (
        type(start) is date
        and type(end) is date
        and start <= end
    ):
        validate_start_is_date(start, "date")
        validate_end_is_date(end, "date")
        validate_start_le_end(start, end, "date")

    # 2. Calculation
    delta = end - start
    return start + timedelta(days=random.randint(0, delta.days))


_DESIGN_NOTES = """
# randomize_date

## Conceptual Overview
- Type: `datetime.date` (Calendar Date).
- Purpose: Represents an idealized calendar date (year, month, day) 
  independent of time zone or time of day.
- Use Case: Used for birthdays, invoice dates, hiring dates, scheduling, 
  and historical log testing.

## Purpose & Architecture
`randomize_date` is a temporal stand-alone randomizer designed to generate 
bounded calendar dates across a uniform distribution of days.

## Design & Implementation Details
- Fast-path Validation: Verifies that both bounds are strictly standard `date` 
  instances (excluding pure `datetime` subclasses) and satisfy `start <= end`.
- Day-based Arithmetic: Computes the difference between `end` and `start` 
  in total days using `(end - start).days`, selects a random day offset 
  via `random.randint(0, delta.days)`, and adds it back to `start` as a `timedelta`.

## Default Values & Edge Cases
- Default: `start = date(2020, 1, 1)`, `end = date(2025, 12, 31)`.
- Equal Bounds (`start == end`): Always returns `start`.
- Leap Years: Correctly handles leap years and variable month lengths through 
  standard library `timedelta` arithmetic.
"""