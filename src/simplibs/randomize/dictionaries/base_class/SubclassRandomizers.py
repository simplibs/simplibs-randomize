from typing import Any, Callable, TypeVar
# Outers
from .RandomizerBase import RandomizerBase
from ._validations import raise_subclass_key_is_not_a_type

K = TypeVar("K", bound=type)  # Key MUST be a class (type)
V = TypeVar("V", bound=Callable[..., Any])


class SubclassRandomizers(RandomizerBase[K, V]):
    """Specialized registry for randomizers bound to class inheritance hierarchies.

    Requires every registered key to be a valid Python class/type (isinstance(key, type)).
    """

    def __setitem__(self, key: K, value: V) -> None:
        """Stores the class-randomizer pair after verifying the key is a valid type."""

        # Base validations (key is not None, callable value) from parent
        super().__setitem__(key, value)

        # Domain-specific validation for subclass registry
        if not isinstance(key, type):
            raise_subclass_key_is_not_a_type(key)

    def search(self, value_type: Any) -> V | None:
        """Finds a matching randomizer based on class inheritance (issubclass).

        Args:
            value_type: Target type hint or class inspected for base class matches.

        Returns:
            Registered generator callable, or None if no base class match is found.
        """
        # If the target value is not a class, inheritance lookup is not applicable
        if not isinstance(value_type, type):
            return None

        # Iterate over registered base types to check inheritance match
        for base_type, randomizer in self.items():
            if issubclass(value_type, base_type):
                return randomizer

        return None


_DESIGN_NOTES = """
# SubclassRandomizers Class

## Conceptual Overview
- Type: `RandomizerBase[K, V]` Subclass (Inheritance-Aware Custom Registry).
- Purpose: Stores randomizer callables bound to base classes and resolves target types dynamically 
  using OOP inheritance checks (`issubclass`).
- Role in Architecture: Backs the global `SUBCLASSES_RANDOMIZERS` singleton, enabling automatic fallback 
  randomization for custom domain classes derived from registered base classes or interfaces.

## Purpose & Architecture
`SubclassRandomizers` extends `RandomizerBase`. It enforces an additional domain constraint: every key 
registered in this dictionary MUST be a valid Python type (`isinstance(key, type)`).

When a type lookup occurs, exact key matches might fail for custom derived subclasses. The `.search()` 
method iterates through registered base classes and returns the first randomizer where `issubclass(value_type, base_type)` 
evaluates to `True`.

## Design & Implementation Details
- Enforced Key Bounds: Overrides `__setitem__` to invoke `super().__setitem__` (validating non-None keys 
  and callable values) followed by `raise_subclass_key_is_not_a_type(key)` if the key is not a `type`.
- Linear Inheritance Search: `.search(value_type)` performs a safe scan over registered base types. Non-class 
  inputs immediately return `None` to prevent `issubclass()` TypeError exceptions.

## Public Interface & Usage
Inherits all public helper methods from `RandomizerBase` (`add`, `add_many`, `remove`, `remove_many`, `remove_all`), 
and adds:
- `search(value_type)`: Performs dynamic `issubclass()` resolution, returning the matching callable or `None`.
"""