import random
from datetime import timedelta
# Inners
from ._validations.timedelta import (
    validate_min_seconds_is_int,
    validate_max_seconds_is_int,
    validate_min_seconds_is_non_negative,
    validate_max_seconds_is_non_negative,
    validate_min_seconds_le_max_seconds,
)


def randomize_timedelta(
    *,
    min_seconds: int = 0,
    max_seconds: int = 60 * 60 * 24 * 30,
) -> timedelta:
    """
    Generates a random time duration/interval.

    Parameters:
        min_seconds (int, optional):
            Minimum duration in seconds.
            Defaults to 0.
        max_seconds (int, optional):
            Maximum duration in seconds.
            Defaults to 2,592,000 (30 days).

    Returns:
        timedelta:
            Random timedelta instance between min_seconds and max_seconds.
    """

    # 1. Validations
    if not (
        type(min_seconds) is int
        and type(max_seconds) is int
        and min_seconds >= 0
        and max_seconds >= 0
        and min_seconds <= max_seconds
    ):
        validate_min_seconds_is_int(min_seconds)
        validate_max_seconds_is_int(max_seconds)
        validate_min_seconds_is_non_negative(min_seconds)
        validate_max_seconds_is_non_negative(max_seconds)
        validate_min_seconds_le_max_seconds(min_seconds, max_seconds)

    # 2. Calculation
    seconds = random.randint(min_seconds, max_seconds)
    return timedelta(seconds=seconds)


_DESIGN_NOTES = """
# randomize_timedelta

## Conceptual Overview
- Type: `datetime.timedelta` (Time Duration / Interval).
- Purpose: Represents the difference between two dates, times, or datetimes 
  expressed in days, seconds, and microseconds.
- Use Case: Used for modeling timeouts, session expiration periods, job execution 
  durations, SLA thresholds, and latency simulations.

## Purpose & Architecture
`randomize_timedelta` is a temporal stand-alone randomizer designed to produce 
random duration objects bounded by minimum and maximum duration in seconds.

## Design & Implementation Details
- Fast-path Validation: Verifies that both limits are non-negative integers 
  satisfying `min_seconds <= max_seconds`. Invokes explicit validators on failure.
- Calculation Engine: Picks a random integer duration in seconds using 
  `random.randint(min_seconds, max_seconds)` and constructs standard `timedelta(seconds=...)`.

## Default Values & Edge Cases
- Default: `min_seconds = 0`, `max_seconds = 2,592,000` (30 days).
- Zero Duration (`min_seconds = 0`, `max_seconds = 0`): Returns `timedelta(0)`.
- Equal Bounds (`min_seconds == max_seconds`): Produces a fixed `timedelta` duration.
"""