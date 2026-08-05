# Inners
from .value_type_name import value_type_name


__all__ = [
    "value_type_name",
]


_DESIGN_NOTES = """
# Randomizer Decorator Tool Package

## Purpose
Provides decorator utilities used to attach dynamic metadata to custom randomizer generator callables.

## Exported Utilities

| Component         | Type      | Description                                                                                     |
| :---------------- | :-------- | :---------------------------------------------------------------------------------------------- |
| `value_type_name` | Decorator | Marks a function parameter to automatically receive target type hint metadata during `randomize()`. |
"""