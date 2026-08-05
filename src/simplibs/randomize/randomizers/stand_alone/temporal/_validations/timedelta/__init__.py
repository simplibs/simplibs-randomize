# Inners
from .validate_max_seconds_is_int import validate_max_seconds_is_int
from .validate_max_seconds_is_non_negative import validate_max_seconds_is_non_negative
from .validate_min_seconds_is_int import validate_min_seconds_is_int
from .validate_min_seconds_is_non_negative import validate_min_seconds_is_non_negative
from .validate_min_seconds_le_max_seconds import validate_min_seconds_le_max_seconds


_DESIGN_NOTES = """
# Timedelta Validations Sub-Package

## Purpose
Provides specialized validation and exception-raising utilities for `randomize_timedelta()`.

## Exported Functions

| Function                             | Description                                                                                     |
| :----------------------------------- | :---------------------------------------------------------------------------------------------- |
| `validate_max_seconds_is_int`        | Enforces that `max_seconds` is strictly an integer.                                              |
| `validate_max_seconds_is_non_negative`| Enforces that `max_seconds` is greater than or equal to `0`.                                     |
| `validate_min_seconds_is_int`        | Enforces that `min_seconds` is strictly an integer.                                              |
| `validate_min_seconds_is_non_negative`| Enforces that `min_seconds` is greater than or equal to `0`.                                     |
| `validate_min_seconds_le_max_seconds`| Enforces that `min_seconds` is less than or equal to `max_seconds`.                             |
"""