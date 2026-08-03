from typing import Any, Callable
# Outers
from ...exceptions import RandomizeError


def raise_param_name_is_not_str(
    param_name: Any,
    func: Callable[..., Any],
) -> None:
    """Vyvolá výjimku oznamující, že param_name předaný do dekorátoru není typu str."""

    func_name = getattr(func, "__name__", str(func))

    raise RandomizeError(
        error_name="INVALID DECORATOR PARAMETER TYPE",
        label="param_name",
        value=param_name,
        problem=f"Expected a str for @value_type_name, but received {type(param_name).__name__}.",
        expected="A string representing the parameter name.",
        how_to_fix=(
            f"Ensure you pass a string value to @value_type_name for function '{func_name}'.",
            f"Example: @value_type_name(\"dict_type\")\ndef {func_name}(...):",
        ),
        context=f"Validation of '@value_type_name' parameter in decorator above {func_name}().",
        exception=TypeError,
    )