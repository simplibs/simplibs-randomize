# Inners
from .ContextualApi import ContextualApi
from .PublickHelpers import PublickHelpers


_DESIGN_NOTES = """
# Commons Mixins Sub-Package

## Purpose
Provides shared core mixins used by both global and local registry implementations.

## Exported Mixin Classes

| Component        | Type  | Description                                                                                     |
| :--------------- | :---- | :---------------------------------------------------------------------------------------------- |
| `ContextualApi`  | Mixin | Provides context manager execution wrappers (`__enter__`, `__exit__`) and randomized actions.   |
| `PublickHelpers` | Mixin | Implements high-level public interface actions (`add`, `add_many`, `remove`, `remove_many`, `reset`).|
"""