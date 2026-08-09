from typing import Callable, Any
# Inners
from ._validations.raise_param_name_is_not_str import raise_param_name_is_not_str


def value_type_name(param_name: str) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """Decorator marking a function parameter to receive the target value type automatically.

    Attaches the parameter name metadata attribute `_value_type_name` to the decorated function.
    This enables resolution mechanisms like `randomize()` to automatically inject the inspected
    target data type into keyword arguments.

    Args:
        param_name: Name of the parameter in the decorated function (e.g., "dict_type", "type_hint").

    Returns:
        Decorator function ready to be applied to the target callable.
    """

    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:

        # 1. Input validation
        if not isinstance(param_name, str):
            raise_param_name_is_not_str(param_name, func)

        # 2. Attach parameter metadata attribute
        func._value_type_name = param_name

        # 3. Return the modified callable
        return func

    return decorator


_DESIGN_NOTES = """
# value_type_name Decorator

## Conceptual Overview
- Type: Higher-Order Decorator Factory.
- Purpose: Attaches dynamic parameter metadata to target randomizer generator callables.
- Role in Architecture: Enables automatic argument injection during type-aware randomization 
  without forcing manual type passing in `kwargs`.

## Mechanism & Injection Flow
Complex randomizers (such as container generators `dict[K, V]`, `list[T]`, or `Union[...]`) often 
require knowledge of the original target type hint to unpack generics or instantiate specific sub-types.

1. **Decoration Time:** `@value_type_name("target_type")` attaches `func._value_type_name = "target_type"`.
2. **Resolution Time:** The `randomize(value_type, **kwargs)` orchestrator inspects the resolved 
   randomizer callable. If `hasattr(randomizer, "_value_type_name")` is `True`, it automatically injects 
   the type hint via `kwargs.setdefault(param_name, value_type)`. This allows all default randomizers 
   to be called cleanly without explicit parameter repetition while still supporting custom configuration.

## Kwargs Precedence Rule
Explicitly passed `kwargs` always take precedence over automatic metadata injection. Using `setdefault` 
ensures that if a caller manually provides a matching keyword argument, `randomize()` preserves 
the explicit caller input and avoids overwriting it.
"""