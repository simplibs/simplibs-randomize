from typing import Annotated, Any, get_args, get_origin


def unwrap_annotated(
    value_type: Any,
) -> Any:
    """Returns the wrapped type of Annotated[T, ...], or value_type itself when it is not Annotated."""

    while get_origin(value_type) is Annotated:
        value_type = get_args(value_type)[0]

    return value_type


_DESIGN_NOTES = """
# unwrap_annotated Helper

## Conceptual Overview
- Type: Type Hint Normalization Utility.
- Purpose: Strips the `Annotated[...]` wrapper, so `Annotated[int, "meters"]` is handled as `int`.
- Role in Architecture: Applied at the start of `randomize()` and `get_randomizer()`, before the lookup and before
  the type is injected into a type-aware randomizer.

## Design & Implementation Details
- Metadata Is Ignored: Only the first argument of `Annotated` (the real type) is kept. The metadata is not interpreted.
- Loop: `Annotated` nested in `Annotated` is flattened by `typing` itself, the loop is only a guard for exotic forms.
- Other Types Pass Through: Anything that is not `Annotated` is returned unchanged, including `None`.
- Nested Occurrences: `list[Annotated[int, ...]]` and `Annotated` inside a Union need no special handling, because
  the inner type reaches `randomize()` again (see `randomize_list`, `randomize_union`).
"""
