# Inners
from .LocalRandomizers import LocalRandomizers


__all__ = [
    "LocalRandomizers",
]


_DESIGN_NOTES = """
# Local Randomizers Tool Package

## Purpose
Exposes the `LocalRandomizers` class, which provides isolated, contextual registries 
for overriding standard global randomizer rules on a per-instance basis.

## Exported Classes

| Class               | Inheritance        | Description                                                                                     |
| :------------------ | :----------------- | :---------------------------------------------------------------------------------------------- |
| `LocalRandomizers`  | `RandomizerBase`   | Contextual dictionary registry supporting local type overrides with global fallbacks.            |
"""