import inspect
from typing import Any, Callable


def _get_randomizer_signature(
    randomizer: Callable[..., Any],
) -> str:
    """Returns the name and the signature of randomizer as text, or only its name when the signature is unavailable."""

    name = getattr(randomizer, "__name__", str(randomizer))

    try:
        return f"{name}{inspect.signature(randomizer)}"
    except (TypeError, ValueError):
        return f"{name}(...)"


_DESIGN_NOTES = """
# _get_randomizer_signature Helper

## Conceptual Overview
- Type: Private Formatting Helper.
- Purpose: Renders `name(parameters)` of a randomizer for the diagnostic output of `raise_randomizer_execution_failed`.
- Role in Architecture: Lets the user see the accepted parameters right in the error, which is the usual fix
  when a wrong keyword argument made the call fail.

## Design & Implementation Details
- Safe Fallback: `inspect.signature` can fail for some callables (`TypeError`, `ValueError`);
  the helper then returns just `name(...)`, so building the error message can never fail.
"""
