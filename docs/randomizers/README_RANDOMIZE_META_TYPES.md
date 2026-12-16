# 🎭 `randomize/meta_types` — Any and None

Two functions for the types that are not a type of their own: "anything" and "nothing".

```python
from simplibs.randomize import randomize_any, get_none
```

| You want … | Use |
|---|---|
| a value of one of several types | `randomize_any` |
| `None` as a generated value | `get_none` |

---

## 🧭 Table of Contents

* [`randomize_any`](#randomize_any)
* [`get_none`](#get_none)
* [Errors of this package](#errors-of-this-package)

[⬅️ Back to main README](../../README.md#-meta_types--any-and-none)

---

### `randomize_any`

Picks one of several candidate types or example values at random and generates a value of it; with
no candidates it gives a `str`.

**Parameters:**
* `*choices` (*Any*): Candidate types (int, list[int], Color, ...) or example values (5, "x") to
  randomly choose from. An example value is a pattern: randomize_any(5) generates a random int, not
  the number 5.

**Returns:**
* `Any`: Randomly generated value based on one of the selected choices.

**Raises:**
* `RandomizeError` (`RANDOMIZE_RESOLVE_NOT_FOUND_ERROR`): A choice has no randomizer; every choice
  is checked on every call, drawn or not.

**Example usage:**
```python
type(randomize_any())                              # -> <class 'str'>
type(randomize_any(int))                           # -> <class 'int'>
type(randomize_any(list[list[int]]))               # -> <class 'list'>
type(randomize_any(5))                             # -> <class 'int'>
{type(randomize_any(int, str)) for _ in range(50)} # -> {<class 'int'>, <class 'str'>}
randomize_any(int, object())                       # -> raises: object() has no randomizer
```

**An example value is a pattern.** `randomize_any(5)` gives a random `int`, not the number `5`: the
value only tells the type. A generic type keeps its arguments (`list[int]`).

**Why the choices are checked first.** A choice without a randomizer would fail only when drawn.
Checking them all makes the failure certain and early.

**Under the hood:**
```python
def randomize_any(
    *choices: Any,
) -> Any:
    from ...randomize import randomize

    # 1. Validation
    for item in choices:
        validate_item_type_has_randomizer(item)

    # 2. Type selection
    selected_type = choice(choices) if choices else str

    # 3. Calculation
    return randomize(selected_type)
```

[▲ Back to top](#-table-of-contents)

---

### `get_none`

Returns `None`; it is the randomizer registered for `NoneType`, so `randomize(None)` and `None`
inside a `Union` have something to call.

**Returns:**
* `None`: Always `None`.

**Raises:** nothing of its own.

**Example usage:**
```python
get_none()                  # -> None
```

**Under the hood:**
```python
def get_none() -> None:
    return None
```

[▲ Back to top](#-table-of-contents)

---

### Errors of this package

| Error name | Card | Wraps | Raised by | When |
|---|---|---|---|---|
| `RANDOMIZE_RESOLVE_NOT_FOUND_ERROR` | `RandomizeError` | `KeyError` | `randomize_any` | A choice has no randomizer. |

`get_none` raises nothing. Errors of the randomizer that `randomize_any` calls surface unchanged.

[⬅️ Back to main README](../../README.md#-meta_types--any-and-none)
