# 🧰 `randomize/tools` — `value_type_name`

**A decorator that tells `randomize()` to hand the requested type to your randomizer.**

A randomizer for a generic type has to know *which* type it is building: `list[int]` or `list[str]`.
`@value_type_name("name")` marks the parameter that should receive it, and `randomize()` fills it
in.

```python
from simplibs.randomize import value_type_name
```

---

## 🧭 Table of Contents

* [`value_type_name`](#value_type_name)
* [Why it is built this way](#why-it-is-built-this-way)
* [Practical usage](#practical-usage)
* [Errors of this package](#errors-of-this-package)

[⬅️ Back to main README](../../README.md#-tools--helpers-for-your-own-randomizers)

---

### `value_type_name`

Marks the parameter of a randomizer that receives the target type, and returns the same function.

**Parameters:**
* `param_name` (*str*): The name of the parameter of the decorated function that should receive the
  type.

**Returns:**
* `Callable[[Callable[..., Any]], Callable[..., Any]]`: The decorator. It stores the name on the
  function as `_value_type_name` and returns the function itself, unchanged.

**Raises:**
* `RandomizeError` (`RANDOMIZE_DECORATOR_PARAM_ERROR`): `param_name` is not a `str`. The error is
  raised when the decorator is applied to a function.

**Example usage:**
```python
@value_type_name("item_type")
def randomize_thing(*, item_type=int):
    return item_type

randomize_thing._value_type_name                  # -> 'item_type'
randomize_thing(item_type=str)                    # -> <class 'str'>

value_type_name(5)(randomize_thing)               # -> raises: the parameter name must be a str
```

**Under the hood:**
```python
def value_type_name(param_name: str) -> Callable[[Callable[..., Any]], Callable[..., Any]]:

    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:

        # 1. Input validation
        if not isinstance(param_name, str):
            raise_param_name_is_not_str(param_name, func)

        # 2. Attach parameter metadata attribute
        func._value_type_name = param_name

        # 3. Return the modified callable
        return func

    return decorator
```

> 💡 The decorator changes nothing about calling the function. Only `randomize()` reads the name, and
> it fills the parameter with `setdefault`, so a value you pass yourself is never overwritten.

[▲ Back to top](#-table-of-contents)

---

## Why it is built this way

* **A mark on the function, not a registry entry.** The randomizer carries its own need. Registering
  it elsewhere would split one fact over two places.
* **The function is returned unchanged.** No wrapper means no extra frame in a traceback and no
  change of the signature that `Accepted signature:` shows in an error.
* **`setdefault`, not assignment.** `randomize(list[int], list_type=list[str])` does what it says:
  an explicit argument beats the automatic one.
* **A `str` is checked at once.** A wrong name would otherwise fail at the first `randomize()` call,
  far from the line that caused it.

---

## Practical usage

A randomizer for your own generic class, written without and with the decorator.

**Without** — the randomizer is called with its defaults and cannot know the item type:

```python
from typing import Generic, TypeVar, get_args

T = TypeVar("T")

class Box(Generic[T]):
    def __init__(self, item):
        self.item = item

def randomize_box(*, box_type=Box):
    (item_type,) = get_args(box_type)
    return Box(randomize(item_type))

RANDOMIZERS[Box] = randomize_box
randomize(Box[int])                               # -> raises: the box_type is the bare Box, it has no item type
```

**With** — `randomize()` passes `Box[int]` as `box_type`:

```python
from typing import Generic, TypeVar, get_args

T = TypeVar("T")

class Box(Generic[T]):
    def __init__(self, item):
        self.item = item

@value_type_name("box_type")
def randomize_box(*, box_type=Box):
    (item_type,) = get_args(box_type)
    return Box(randomize(item_type))

RANDOMIZERS[Box] = randomize_box
type(randomize(Box[int]).item)                    # -> <class 'int'>
type(randomize(Box[str]).item)                    # -> <class 'str'>
```

---

### Errors of this package

| Error name | Card | Wraps | Raised by | When |
|---|---|---|---|---|
| `RANDOMIZE_DECORATOR_PARAM_ERROR` | `RandomizeError` | `TypeError` | `value_type_name` | `param_name` is not a `str`. |

[⬅️ Back to main README](../../README.md#-tools--helpers-for-your-own-randomizers)
