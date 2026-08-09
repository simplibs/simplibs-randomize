# Inners
from .raise_randomizer_execution_failed import raise_randomizer_execution_failed
from .raise_randomizer_not_found import raise_randomizer_not_found


_DESIGN_NOTES = """
# Validations Sub-Package

## Purpose
Provides specialized exception raising and validation helper utilities for randomizer execution and lookup failures.

## Exported Functions

| Function                            | Description                                                                                     |
| :---------------------------------- | :---------------------------------------------------------------------------------------------- |
| `raise_randomizer_execution_failed` | Wraps runtime exceptions into a structured `RandomizeError` during generation.                  |
| `raise_randomizer_not_found`        | Signals unresolvable target types or annotations during registry lookup.                        |
"""