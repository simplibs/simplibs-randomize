# Inners
from .extract_type_and_kwargs import extract_type_and_kwargs
from .process_item import process_item


_DESIGN_NOTES = """
# Bulk Processor Helpers Sub-Package

## Purpose
Provides internal parameter normalization and item processing helpers for the bulk randomization tool.

## Exported Functions

| Function                  | Description                                                                                     |
| :------------------------ | :---------------------------------------------------------------------------------------------- |
| `extract_type_and_kwargs` | Normalizes input specifications into `(value_type, kwargs_mapping)` 2-tuples.                  |
| `process_item`            | Dispatches single items to `get_randomizer` or `randomize` based on the execution mode flag.    |
"""