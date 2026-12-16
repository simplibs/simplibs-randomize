def _get_value_type_example(
    type_name: str,
) -> str:
    """Resolves and returns the type annotation string for collection randomizers in code examples.

    Collection randomizers (such as randomize_dict, randomize_list, etc.) require an explicit
    type argument as their first parameter in usage examples (e.g., list[str]). In contrast,
    primitive randomizers (such as randomize_str, randomize_bytes) do not require a type argument.

    Args:
        type_name: The string identifier of the target type (e.g., 'dict', 'list', 'str').

    Returns:
        A formatted string snippet with the type parameter and a trailing comma if applicable,
        or an empty string for primitives where no type argument is needed.
    """

    _value_type_examples: dict[str, str] = {
        "dict": "dict[str, int], ",
        "list": "list[str], ",
        "set": "set[str], ",
        "tuple": "tuple[str, ...], ",
    }

    return _value_type_examples.get(type_name, "")


_DESIGN_NOTES = """
# _get_value_type_example Helper Utility

## Conceptual Overview
- Type: Internal Formatting Utility (Shared).
- Purpose: Dynamically generates the appropriate type-hinting portion for usage examples inside error messages.
- Role in Architecture: Bridges the gap between collection randomizers (which require explicit generic type specifications like `list[str]`) and primitive randomizers (which do not require type arguments), ensuring clean, accurate examples in validation errors.

## Behavior Details
- **Collections (`dict`, `list`, `set`, `tuple`):** Returns a formatted type string with a trailing comma and space (e.g., `"list[str], "`) to seamlessly fit into function call parameters.
- **Primitives (`str`, `bytes`, etc.):** Returns an empty string `""` since these functions are called directly without a type argument.

## Execution Flow
1. Look up the `type_name` in the internal `_value_type_examples` mapping.
2. Return the mapped type string if it's a collection, or default to an empty string (`""`) for primitives.
"""