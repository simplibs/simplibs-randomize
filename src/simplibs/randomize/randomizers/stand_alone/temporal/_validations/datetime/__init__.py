# Inners
from .validate_end_is_datetime import validate_end_is_datetime
from .validate_start_is_datetime import validate_start_is_datetime
from .validate_start_le_end import validate_start_le_end


_DESIGN_NOTES = """
# Datetime Validations Sub-Package

## Purpose
Provides specialized validation and exception-raising utilities for `randomize_datetime()`.

## Exported Functions

| Function                    | Description                                                                                     |
| :-------------------------- | :---------------------------------------------------------------------------------------------- |
| `validate_end_is_datetime`  | Enforces that `end` is strictly a `datetime.datetime` instance.                                 |
| `validate_start_is_datetime`| Enforces that `start` is strictly a `datetime.datetime` instance.                               |
| `validate_start_le_end`     | Enforces that `start` is less than or equal to `end`.                                           |
"""