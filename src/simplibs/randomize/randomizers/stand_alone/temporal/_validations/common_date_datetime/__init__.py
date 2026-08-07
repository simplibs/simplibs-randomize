# Inners
from .validate_end_is_date import validate_end_is_date
from .validate_end_is_date import validate_end_is_date as validate_end_is_datetime
from .validate_start_is_date import validate_start_is_date
from .validate_start_is_date import validate_start_is_date as validate_start_is_datetime
from .validate_start_le_end import validate_start_le_end


_DESIGN_NOTES = """
# Date Validations Sub-Package

## Purpose
Provides specialized validation and exception-raising utilities for `randomize_date()`.

## Exported Functions

| Function                  | Description                                                                                     |
| :------------------------ | :---------------------------------------------------------------------------------------------- |
| `validate_end_is_date`    | Enforces that `end` is strictly a `datetime.date` instance.                                     |
| `validate_start_is_date`  | Enforces that `start` is strictly a `datetime.date` instance.                                   |
| `validate_start_le_end`   | Enforces that `start` is less than or equal to `end`.                                           |
"""