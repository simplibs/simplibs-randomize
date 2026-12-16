# 🕰️ `randomize/temporal` — Dates and times

Four functions that generate a date, a date with a time, a time of day and a duration.

```python
from simplibs.randomize import randomize_date, randomize_datetime, randomize_time, randomize_timedelta
```

| You want … | Use |
|---|---|
| a calendar day | `randomize_date` |
| a day with a time, with or without a timezone | `randomize_datetime` |
| a time of day, independent of any day | `randomize_time` |
| a length of time | `randomize_timedelta` |

---

## A note on the defaults

`randomize_date` and `randomize_datetime` default to the years `2020` to `2025`, `randomize_time` to
the whole day and `randomize_timedelta` to `0` seconds up to 30 days. All bounds are included.

---

## 🧭 Table of Contents

* [`randomize_date`](#randomize_date)
* [`randomize_datetime`](#randomize_datetime)
* [`randomize_time`](#randomize_time)
* [`randomize_timedelta`](#randomize_timedelta)
* [Errors of this package](#errors-of-this-package)

[⬅️ Back to main README](../../README.md#-temporal--dates-and-times)

---

### `randomize_date`

Generates a random calendar `date` inside a range, both ends included.

**Parameters:**
* `start` (*date*, keyword-only, default `date(2020, 1, 1)`): Earliest allowable date (inclusive).
* `end` (*date*, keyword-only, default `date(2025, 12, 31)`): Latest allowable date (inclusive).

**Returns:**
* `date`: Random date object from the interval [start, end].

**Raises:**
* `RandomizeError` (`RANDOMIZE_PARAM_TYPE_ERROR`): `start` or `end` is not a `date`; a `datetime` is
  refused.
* `RandomizeError` (`RANDOMIZE_PARAM_RANGE_ERROR`): `start` is later than `end`.

**Example usage:**
```python
from datetime import date

randomize_date(start=date(2020, 2, 2), end=date(2020, 2, 2))      # -> datetime.date(2020, 2, 2)
randomize_date(start=date(2020, 1, 1), end=date(2020, 1, 3))      # random: 1 January, 2 January or 3 January 2020
randomize_date(start=date(2025, 1, 1), end=date(2020, 1, 1))      # -> raises: start is later than end
```

**Why a `datetime` is refused.** A `datetime` is also a `date`, but a `datetime` bound would
silently lose its time of day. Use `randomize_datetime` for those.

<details>
<summary>🔍 Under the hood</summary>

```python
def randomize_date(
    *,
    start: date = date(2020, 1, 1),
    end: date = date(2025, 12, 31),
) -> date:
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
```

</details>

[▲ Back to top](#-table-of-contents)

---

### `randomize_datetime`

Generates a random `datetime` inside a range, either with no timezone or with one.

**Parameters:**
* `start` (*datetime*, keyword-only, default `datetime(2020, 1, 1)`): Earliest allowable timestamp
  (inclusive).
* `end` (*datetime*, keyword-only, default `datetime(2025, 12, 31)`): Latest allowable timestamp
  (inclusive).

**Returns:**
* `datetime`: Random datetime object from the interval [start, end].

**Raises:**
* `RandomizeError` (`RANDOMIZE_PARAM_TYPE_ERROR`): `start` or `end` is not a `datetime`; a plain
  `date` is refused.
* `RandomizeError` (`RANDOMIZE_DATETIME_TIMEZONE_MIX_ERROR`): One bound has a timezone and the other
  has none.
* `RandomizeError` (`RANDOMIZE_PARAM_RANGE_ERROR`): `start` is later than `end`.

**Example usage:**
```python
from datetime import datetime, timedelta, timezone

moment = datetime(2026, 6, 6, 12, 30, 15, 123)
randomize_datetime(start=moment, end=moment)                                       # -> datetime.datetime(2026, 6, 6, 12, 30, 15, 123)

aware = datetime(2020, 1, 1, tzinfo=timezone.utc)
randomize_datetime(start=aware, end=aware + timedelta(days=1)).tzinfo              # -> datetime.timezone.utc
randomize_datetime(start=aware, end=datetime(2020, 1, 2))                          # -> raises: one bound has a timezone, the other has none
```

**How the moment is drawn.** The result is `start` plus a whole number of seconds, never later than
`end`. A range shorter than one second is drawn in microseconds instead. The result has the timezone
of `start`.

**Why mixed bounds are refused.** A naive and an aware `datetime` cannot be compared in Python. The
check runs first, so the error says what is wrong instead of a bare `TypeError` from the comparison.

<details>
<summary>🔍 Under the hood</summary>

```python
def randomize_datetime(
    *,
    start: datetime = datetime(2020, 1, 1),
    end: datetime = datetime(2025, 12, 31),
) -> datetime:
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
```

</details>

> 💡 Two aware bounds may have different timezones; they are compared as moments in time.

[▲ Back to top](#-table-of-contents)

---

### `randomize_time`

Generates a random time of day, whose hour lies in a range.

**Parameters:**
* `min_hour` (*int*, keyword-only, default `0`): Minimum allowable hour (0 to 23).
* `max_hour` (*int*, keyword-only, default `23`): Maximum allowable hour (0 to 23).

**Returns:**
* `time`: Random time object with hours, minutes, and seconds.

**Raises:**
* `RandomizeError` (`RANDOMIZE_PARAM_TYPE_ERROR`): `min_hour` or `max_hour` is not an `int` (a
  `bool` is refused).
* `RandomizeError` (`RANDOMIZE_PARAM_BOUNDS_ERROR`): `min_hour` or `max_hour` is outside `0` to
  `23`.
* `RandomizeError` (`RANDOMIZE_PARAM_RANGE_ERROR`): `min_hour` is greater than `max_hour`.

**Example usage:**
```python
randomize_time(min_hour=23, max_hour=23).hour      # -> 23
randomize_time(min_hour=9, max_hour=17).hour       # random: 9 to 17
randomize_time(min_hour=24)                        # -> raises: min_hour is outside 0 to 23
```

**What the range means.** Only the hour is limited. The minute and the second are random, so
`max_hour=17` can give `17:59:59`. The result has no microseconds and no timezone.

<details>
<summary>🔍 Under the hood</summary>

```python
def randomize_time(
    *,
    min_hour: int = 0,
    max_hour: int = 23,
) -> time:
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
```

</details>

[▲ Back to top](#-table-of-contents)

---

### `randomize_timedelta`

Generates a random duration in whole seconds.

**Parameters:**
* `min_seconds` (*int*, keyword-only, default `0`): Minimum duration in seconds.
* `max_seconds` (*int*, keyword-only, default `60 * 60 * 24 * 30`): Maximum duration in seconds.

**Returns:**
* `timedelta`: Random timedelta instance between min_seconds and max_seconds.

**Raises:**
* `RandomizeError` (`RANDOMIZE_PARAM_TYPE_ERROR`): `min_seconds` or `max_seconds` is not an `int` (a
  `bool` is refused).
* `RandomizeError` (`RANDOMIZE_PARAM_BOUNDS_ERROR`): `min_seconds` or `max_seconds` is negative.
* `RandomizeError` (`RANDOMIZE_PARAM_RANGE_ERROR`): `min_seconds` is greater than `max_seconds`.

**Example usage:**
```python
randomize_timedelta(min_seconds=60, max_seconds=60)      # -> datetime.timedelta(seconds=60)
randomize_timedelta(max_seconds=10).seconds              # random: 0 to 10
randomize_timedelta(min_seconds=-1)                      # -> raises: min_seconds is negative
```

<details>
<summary>🔍 Under the hood</summary>

```python
def randomize_timedelta(
    *,
    min_seconds: int = 0,
    max_seconds: int = 60 * 60 * 24 * 30,
) -> timedelta:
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
```

</details>

[▲ Back to top](#-table-of-contents)

---

### Errors of this package

| Error name | Card | Wraps | Raised by | When |
|---|---|---|---|---|
| `RANDOMIZE_PARAM_TYPE_ERROR` | `RandomizeError` | `TypeError` | all four | A parameter has the wrong type. |
| `RANDOMIZE_PARAM_BOUNDS_ERROR` | `RandomizeError` | `ValueError` | `randomize_time`, `randomize_timedelta` | An hour is outside `0` to `23`, or a number of seconds is negative. |
| `RANDOMIZE_PARAM_RANGE_ERROR` | `RandomizeError` | `ValueError` | all four | A start is later than its end, or a minimum is greater than its maximum. |
| `RANDOMIZE_DATETIME_TIMEZONE_MIX_ERROR` | `RandomizeError` | `TypeError` | `randomize_datetime` | One bound has a timezone and the other has none. |

[⬅️ Back to main README](../../README.md#-temporal--dates-and-times)
