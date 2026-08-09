# Inners
from .RandomizeError import RandomizeError


__all__ = [
    "RandomizeError",
]


_DESIGN_NOTES = """
# Randomize Exceptions Package

## Purpose
Provides the root exception class and error handling infrastructure for the SimpleRandom library.

## Exported Components

| Component        | Type      | Description                                                                 |
| :--------------- | :-------- | :-------------------------------------------------------------------------- |
| `RandomizeError` | Exception | Base library exception class providing traceback frame filtering and dual inheritance. |
"""