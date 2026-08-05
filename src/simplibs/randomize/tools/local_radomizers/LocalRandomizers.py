from typing import Any, Callable
# Outers
from ...dictionaries.base_class import RandomizerBase
# Inners
from ._helpers import get_random_value as _get_random_value
from ._helpers import get_randomizer as _get_randomizer
from ._helpers import process_bulk


class LocalRandomizers(RandomizerBase):
    """Local randomizer registry supporting contextual rule overrides with global fallbacks.

    Inherits full `MutableMapping` dictionary capabilities from `RandomizerBase` to allow registering
    custom local randomizer callables. When looking up randomizers or generating values, the instance
    first checks its local dictionary entries before automatically falling back to global registries.
    """

    def get_randomizer(
        self,
        value_type: Any,
    ) -> Callable[..., Any] | None:
        """Finds a randomizer generator callable for the specified data type hint.

        Lookup follows a prioritized pipeline checking the local instance registry first,
        followed by global registries (exact key -> generic origin -> value type -> subclass).

        Args:
            value_type: Target data type hint, class, or object for which to find a randomizer
                (e.g., int, str, list[int], or a custom user class).

        Returns:
            Callable generator function, or None if no matching randomizer was found
            locally or globally (or if value_type is None).
        """
        return _get_randomizer(self, value_type)

    def get_random_value(
        self,
        value_type: Any,
        **kwargs: Any,
    ) -> Any:
        """Generates and returns a random value based on the specified target data type.

        Resolves the appropriate randomizer callable (checking local overrides first with global fallbacks)
        and executes it with any passed keyword arguments.

        Args:
            value_type: Target data type determining the random value generation logic.
            **kwargs: Additional optional keyword parameters passed directly to the resolved randomizer
                (e.g., min_value, max_value, length, etc.).

        Returns:
            Generated random value of the target type, or None if value_type is None.

        Raises:
            RandomizeError: If no randomizer could be resolved locally or globally,
                or if value generation failed unexpectedly during execution.
        """
        return _get_random_value(self, value_type, **kwargs)

    def bulk_get_random_value(
        self,
        *items: Any,
    ) -> Any:
        """Bulk generates random values for multiple target data type specifications.

        Accepts either a series of positional arguments or a single dictionary mapping.
        Individual item specifications can be standalone type hints (e.g., int) or 2-tuples
        of `(value_type, kwargs_dict)`.

        Args:
            *items: One or more specifications to generate.
                - Positional syntax: bulk_get_random_value(int, (str, {"min_length": 5}))
                - Mapping syntax: bulk_get_random_value({"age": int, "code": str})

        Returns:
            A tuple of generated values for positional specifications,
            or a dictionary preserving original keys with generated values for mapping specifications.
        """
        return process_bulk(items, method=self.get_random_value, pass_kwargs=True)

    def bulk_get_randomizer(
        self,
        *items: Any,
    ) -> Any:
        """Bulk resolves randomizer generator callables for multiple target data type specifications.

        Operates analogously to `bulk_get_random_value`, but returns the raw generator callables (Callable)
        instead of executing value randomization.

        Args:
            *items: One or more specifications to resolve (standalone type hints or 2-tuples with kwargs).
                Any kwargs included in 2-tuple item definitions are ignored during lookup.

        Returns:
            A tuple of resolved callables (Callable | None) for positional specifications,
            or a dictionary mapping preserving original keys for mapping specifications.
        """
        return process_bulk(items, method=self.get_randomizer, pass_kwargs=False)


_DESIGN_NOTES = """
# LocalRandomizers Class

## Conceptual Overview
- Type: Subclass of `RandomizerBase` (`MutableMapping`).
- Purpose: Contextual, isolated randomizer registry allowing scope-local type rule overrides.
- Role in Architecture: Enables local dictionary-like instantiation where users can register 
  custom type randomizers without mutating the global runtime state (`USER_RANDOMIZERS` or `GLOBAL_RANDOMIZERS`).

## Core Features & Delegation Architecture

1. **Dictionary Inheritance (`RandomizerBase`):**
   - Inherits strict key validation (must be type hints or classes) and value validation (must be callables).
   - Functions directly as a dictionary (e.g., `local_reg[int] = custom_int_generator`).

2. **Local-First Interleaved Fallback Resolution (`get_randomizer` & `get_random_value`):**
   - Delegates method execution to private helpers (`_get_randomizer` and `_get_random_value`).
   - Ensures local entries override global defaults at every step of the resolution pipeline 
     before falling back to `GLOBAL_RANDOMIZERS` or `SUBCLASSES_RANDOMIZERS`.

3. **Bulk Processing APIs (`bulk_get_random_value` & `bulk_get_randomizer`):**
   - Delegates iteration and parameter extraction to `process_bulk`.
   - Supports both positional tuple returns and dictionary mapping returns.
   - `bulk_get_random_value` unpacks extracted kwargs (`pass_kwargs=True`).
   - `bulk_get_randomizer` ignores kwargs during lookup (`pass_kwargs=False`).
"""