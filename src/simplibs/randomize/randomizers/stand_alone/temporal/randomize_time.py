import random
from datetime import time
# Inners
from ._validations.time import (
    validate_min_hour_is_int,
    validate_max_hour_is_int,
    validate_min_hour_in_range,
    validate_max_hour_in_range,
    validate_min_hour_le_max_hour,
)


def randomize_time(
    *,
    min_hour: int = 0,
    max_hour: int = 23,
) -> time:
    """
    Generates a random time of day (independent of date).

    Parameters:
        min_hour (int, optional):
            Minimum allowable hour (0 to 23).
            Defaults to 0.
        max_hour (int, optional):
            Maximum allowable hour (0 to 23).
            Defaults to 23.

    Returns:
        time:
            Random time object with hours, minutes, and seconds.
    """

    # 1. Validations
    if not (
        type(min_hour) is int
        and type(max_hour) is int
        and 0 <= min_hour <= 23
        and 0 <= max_hour <= 23
        and min_hour <= max_hour
    ):
        validate_min_hour_is_int(min_hour)
        validate_max_hour_is_int(max_hour)
        validate_min_hour_in_range(min_hour)
        validate_max_hour_in_range(max_hour)
        validate_min_hour_le_max_hour(min_hour, max_hour)

    # 2. Calculation
    hour = random.randint(min_hour, max_hour)
    minute = random.randint(0, 59)
    second = random.randint(0, 59)
    return time(hour=hour, minute=minute, second=second)


_DESIGN_NOTES = """
# randomize_time

## Conceptual Overview
- Type: `datetime.time` (Time of Day).
- Purpose: Represents a specific time of day (hour, minute, second) 
  independent of any particular calendar date.
- Use Case: Used for opening/closing hours, cron schedules, daily alarms, 
  opening shift intervals, and time-only mock data.

## Purpose & Architecture
`randomize_time` is a temporal stand-alone randomizer designed to produce 
random time instances with hour-level boundary constraints and randomized 
minute and second components.

## Design & Implementation Details
- Fast-path Validation: Verifies that both hour bounds are integers in the valid 
  24-hour range (`0–23`) satisfying `min_hour <= max_hour`.
- Randomization Strategy: Hour is picked uniformly within `[min_hour, max_hour]`, 
  while minutes and seconds are independently chosen across their full valid 
  ranges (`0–59`).

## Default Values & Edge Cases
- Default: `min_hour = 0`, `max_hour = 23` (full 24-hour day).
- Narrow Hour Window (`min_hour == max_hour`): Constrains output to a specific 
  hour while keeping minutes and seconds fully random.
"""