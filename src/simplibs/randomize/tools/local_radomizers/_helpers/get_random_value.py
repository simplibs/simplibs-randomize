from typing import Any, TYPE_CHECKING, Callable
# Outers
from ..._randomize_validations import (
    raise_randomizer_not_found,
    raise_randomizer_execution_failed,
)
# Annotations
if TYPE_CHECKING:
    from ..LocalRandomizers import LocalRandomizers


def get_random_value(
    self: "LocalRandomizers",
    value_type: Any,
    **kwargs: Any,
) -> Any:
    """Generates a random value using local-first randomizer lookup resolution.

    Args:
        self: The local registry instance (LocalRandomizers).
        value_type: Target data type hint, class, or object for which to generate a random value.
        **kwargs: Additional keyword parameters passed directly to the resolved randomizer.

    Returns:
        Generated random value of the target type, or None if value_type is None.

    Raises:
        RandomizerNotFoundError: If no matching randomizer callable could be resolved locally or globally.
        RandomizerExecutionFailedError: If randomizer execution fails unexpectedly.
    """

    # 1. Filter out None value input
    if value_type is None:
        return None

    # 2. Resolve randomizer via local lookup pipeline or raise error
    randomizer = self.get_randomizer(value_type)
    if randomizer is None:
        raise_randomizer_not_found(value_type, local=True)

    # 3. Inject value_type into kwargs via _value_type_name metadata (if present)
    param_name = getattr(randomizer, "_value_type_name", None)
    if param_name is not None:
        # noinspection PyTypeChecker
        # setdefault guarantees explicit user kwargs take precedence over automatic metadata injection
        kwargs.setdefault(param_name, value_type)

    # 4. Compute and return generated value wrapped in error safety
    try:
        return randomizer(**kwargs)

    # 5. Handle unexpected runtime execution failure
    except Exception as err:
        randomizer: Callable[..., Any]
        raise_randomizer_execution_failed(
            value_type=value_type,
            randomizer=randomizer,
            kwargs=kwargs,
            original_exception=err,
        )


_DESIGN_NOTES = """
# Local get_random_value Helper Function

## Conceptual Overview
- Type: Localized Orchestration Engine / Method Helper.
- Purpose: Executes value generation for a `LocalRandomizers` instance, leveraging its localized 
  lookup pipeline.
- Role in Architecture: Backs the `randomize()` and `get_random_value()` methods on `LocalRandomizers`.

## Design Rationale & Global Mirroring
- **Mirroring Global Facade:** Functions as a contextual equivalent to the global `simplibs.randomize.randomize` 
  function. Instead of querying `get_randomizer()` globally, it invokes `self.get_randomizer(value_type)` to 
  ensure local overrides take precedence.
- **Error Formatting Context:** Passes `local=True` to `raise_randomizer_not_found` when resolution fails, 
  providing accurate diagnostic context indicating that both local contextual registries and global fallbacks 
  were scanned without finding a match.
- **Metadata Injection:** Preserves identical `@value_type_name` decorator parameter injection behavior, 
  ensuring full parity between global and local execution APIs.
"""