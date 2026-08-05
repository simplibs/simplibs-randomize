# Inners
from .validate_max_hour_in_range import validate_max_hour_in_range
from .validate_max_hour_is_int import validate_max_hour_is_int
from .validate_min_hour_in_range import validate_min_hour_in_range
from .validate_min_hour_is_int import validate_min_hour_is_int
from .validate_min_hour_le_max_hour import validate_min_hour_le_max_hour


_DESIGN_NOTES = """
# Time Validations Sub-Package

## Purpose
Provides specialized validation and exception-raising utilities for `randomize_time()`.

## Exported Functions

| Function                       | Description                                                                                     |
| :----------------------------- | :---------------------------------------------------------------------------------------------- |
| `validate_max_hour_in_range`   | Enforces that `max_hour` falls within the range `0–23`.                                         |
| `validate_max_hour_is_int`     | Enforces that `max_hour` is strictly an integer.                                                 |
| `validate_min_hour_in_range`   | Enforces that `min_hour` falls within the range `0–23`.                                         |
| `validate_min_hour_is_int`     | Enforces that `min_hour` is strictly an integer.                                                 |
| `validate_min_hour_le_max_hour`| Enforces that `min_hour` is less than or equal to `max_hour`.                                   |
"""