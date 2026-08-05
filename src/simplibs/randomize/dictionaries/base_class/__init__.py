# Inners
from .RandomizerBase import RandomizerBase
from .SubclassRandomizers import SubclassRandomizers


__all__ = [
    "RandomizerBase",
    "SubclassRandomizers",
]


_DESIGN_NOTES = """
# Base Class Dictionaries Sub-Package

## Purpose
Provides the foundational custom dictionary classes used throughout the randomizer library.
It exports the core validating base class `RandomizerBase` and its inheritance-aware 
specialization `SubclassRandomizers`.

## Exported Classes

| Category       | Description                                                                                     |
| :------------- | :---------------------------------------------------------------------------------------------- |
| **Base Class** | Custom `MutableMapping` dictionary with input validation for keys and generator callables.       |
| **Subclass**   | Inheritance-aware registry extending `RandomizerBase` with `issubclass()` dynamic lookup logic.|
"""