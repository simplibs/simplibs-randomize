from typing import TYPE_CHECKING, Any
# Annotations
if TYPE_CHECKING:
    from contextlib import AbstractContextManager


class ContextualApi:
    """Provides context-bound execution wrappers for core randomization functions.

    Allows registries to act as standalone entry points for randomizers and bulk
    generation by automatically binding the registry context during execution.
    """

    def get_randomizer(
        self: "AbstractContextManager",
        value_type: Any = None
    ) -> Any:
        """Finds the corresponding randomizer generator callable within this registry context.

        The search executes across a 5-step fallback pipeline: exact key matching,
        generic origin resolution, value-type inspection, and inheritance (subclass) lookup.

        Args:
            value_type: Data type hint, class, or object for which to find a randomizer.

        Returns:
            Callable generator function, or None if no matching randomizer was found
            or if value_type is None.
        """
        from .....get_randomizer import get_randomizer
        with self:
            return get_randomizer(value_type)

    def randomize(
        self: "AbstractContextManager",
        value_type: Any = None,
        **kwargs: Any
    ) -> Any:
        """Generates a random value based on the provided target data type within this registry context.

        Args:
            value_type: Target data type hint, class, or type construct
                (e.g., int, str, dict[str, int], Union[int, str]).
            **kwargs: Additional keyword parameters passed directly to the resolved randomizer.

        Returns:
            Generated random value of the target type, or None if value_type is None.

        Raises:
            RandomizerNotFoundError: If no matching randomizer callable could be resolved.
            RandomizerExecutionFailedError: If randomizer execution fails unexpectedly.
        """
        from .....randomize import randomize
        with self:
            return randomize(value_type, **kwargs)

    def bulk_randomizer(
        self: "AbstractContextManager",
        *items: Any,
        get_randomizers: bool = False
    ) -> Any:
        """Bulk generates random values or retrieves randomizer callables within this registry context.

        Args:
            *items: One or more target specifications. Each item can be either a target data type hint,
                or a 2-tuple of `(value_type, kwargs_mapping)`. If a single dictionary argument is provided,
                the result is returned as a dictionary preserving the original keys (with dictionary values
                formatted as type hints or 2-tuples).
            get_randomizers: Flag determining whether to return resolved generator callables (Callable)
                instead of executing value randomization.

        Returns:
            A tuple of generated values/randomizers (for positional arguments),
            or a dictionary mapping (if a single dictionary was passed as input).
        """
        from .....bulk_randomizer import bulk_randomizer
        with self:
            return bulk_randomizer(*items, get_randomizers=get_randomizers)


_DESIGN_NOTES = """
# ContextualApi Mixin

## Conceptual Overview
- Type: Mixin Class for Registry Context Binding.
- Purpose: Exposes direct methods (`get_randomizer`, `randomize`, `bulk_randomizer`) on registry instances 
  that automatically wrap execution in a `with self:` context manager block.
- Role in Architecture: Bridges instance-level registry states with module-level functional entry points, 
  eliminating boilerplate code when working with local or custom registries.

## Purpose & Architecture
- Normally, utilizing a custom or local registry requires explicit context manager syntax:
```python
with LocalRegistry() as reg:
  reg.add(MyType, my_randomizer)
  value = randomize(dict[str, MyType])
```

* The `ContextualApi` mixin encapsulates this context management directly into the registry instance methods,
enabling concise one-liners:
```python
reg = LocalRegistry()
reg.add(MyType, my_randomizer)
value = reg.randomize(dict[str, MyType])

```

## Design & Implementation Details

* **Type Safety:** Uses `AbstractContextManager` type hinting and local imports inside methods to avoid
circular dependencies between registries and core randomizer modules.
* **Seamless Integration:** Dynamically imports module-level functions (`get_randomizer`, `randomize`, `bulk_randomizer`),
activates the registry via standard context protocol (`with self:`), and delegates execution transparently.
"""