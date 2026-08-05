# Inners
from .get_random_value import get_random_value
from .get_randomizer import get_randomizer
from .process_bulk import process_bulk


__all__ = [
    "get_random_value",
    "get_randomizer",
    "process_bulk",
]


_DESIGN_NOTES = """
# Local Randomizers Helpers Sub-Package

## Purpose
Provides helper logic modules powering the instance methods of `LocalRandomizers`.

## Exported Helpers

| Helper             | Type     | Description                                                                                     |
| :----------------- | :------- | :---------------------------------------------------------------------------------------------- |
| `get_randomizer`   | Function | Executes prioritized interleaved lookup (Local instance -> Global registries fallback).          |
| `get_random_value` | Function | Orchestrates local value generation with dynamic argument injection and exception wrapping.     |
| `process_bulk`     | Function | Manages batch iteration for positional tuples and key-value mapping inputs.                     |
| `_process_methods` | Function | Unpacks parameters for single bulk items and dispatches execution to bound instance methods.    |
"""