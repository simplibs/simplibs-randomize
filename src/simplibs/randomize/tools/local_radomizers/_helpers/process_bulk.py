from typing import Any, Callable
# Outers
from ._process_methods import _process_methods


def process_bulk(
    items: tuple[Any, ...],
    method: Callable[..., Any],
    *,
    pass_kwargs: bool = True,
) -> Any:
    """Interní procesor pro hromadné operace nad registrem."""

    # 1. Slovníková varianta
    # {"a": int, "b": (str, {"min_length": 5})}
    if len(items) == 1 and isinstance(items[0], dict):
        return {
            key: _process_methods(item, method, pass_kwargs)
            for key, item in items[0].items()
        }

    # 2. Pozicionální varianta
    # (int, str, (float, {"min_val": 0}))
    return tuple(
        _process_methods(item, method, pass_kwargs)
        for item in items
    )