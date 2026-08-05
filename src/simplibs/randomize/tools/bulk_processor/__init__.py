# Inners
from ._helpers import extract_type_and_kwargs
from .bulk_randomizer import bulk_randomizer


__all__ = [
    "bulk_randomizer",
    "extract_type_and_kwargs",
]


_DESIGN_NOTES = """
# Bulk Processor Tool Package

## Purpose
Serves as the main entry point for bulk randomization operations. It exposes the primary 
`bulk_randomizer` utility function alongside the `extract_type_and_kwargs` parameter 
normalization helper for batch processing specifications.

## Exported Utilities

| Component                 | Type     | Description                                                                                     |
| :------------------------ | :------- | :---------------------------------------------------------------------------------------------- |
| `bulk_randomizer`         | Function | Batch processes multiple target specifications (positional or dictionary-based).                 |
| `extract_type_and_kwargs` | Function | Normalizes standalone type hints or `(type, kwargs)` tuples into standard 2-element tuples.      |
"""