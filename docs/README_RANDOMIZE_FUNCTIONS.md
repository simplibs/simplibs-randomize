# 🎲 `randomize` — Generate a value for a type

Three functions that sit on top of the registry: one generates a value for a type, one only finds
the randomizer, one does either for many types at once. They are the everyday entry points of the
library; the [randomizers](randomizers/README_RANDOMIZE_PRIMITIVES.md) they call are listed by
domain.

```python
from simplibs.randomize import randomize, get_randomizer, bulk_randomizer
```

| You want … | Use |
|---|---|
| one value of a type | `randomize` |
| the function that would generate it | `get_randomizer` |
| many values, each with its own parameters | `bulk_randomizer` |

---

## A note on the active registry

All three work with the **active** registry: the global
[`RANDOMIZERS`](registry/README_RANDOMIZE_REGISTRY.md#randomizers) normally, a
[`LocalRegistry`](registry/README_RANDOMIZE_LOCAL_REGISTRY.md) inside its `with` block. Nothing is
passed along: every nested lookup, for the items of a `list[MyType]` or a variant of a `Union`, asks
the same registry.

---

## 🧭 Table of Contents

* [`randomize`](#randomize)
* [`get_randomizer`](#get_randomizer)
* [`bulk_randomizer`](#bulk_randomizer)
* [Errors of this package](#errors-of-this-package)

[⬅️ Back to main README](../README.md#-randomize--generate-a-value-for-a-type)

---

### `randomize`

Generates a random value for any type the library knows, a generic type and a type of your own
included.

**Parameters:**
* `value_type` (*Any*, default `None`): Target data type hint, class, or type construct (e.g., int,
  str, dict[str, int], Union[int, str]). Annotated[T, ...] is generated as T; its metadata is
  ignored. **kwargs: Additional keyword parameters passed directly to the resolved randomizer.

**Returns:**
* `Any`: Generated random value of the target type, or None if value_type is None.

**Raises:**
* `RandomizeError` (`RANDOMIZE_RESOLVE_NOT_FOUND_ERROR`): No randomizer exists for `value_type`.
* `RandomizeError` (`RANDOMIZE_RESOLVE_EXECUTION_FAILED_ERROR`): The randomizer raised an error that
  is not a `RandomizeError`; the original error is wrapped.

**Example usage:**
```python
from typing import Annotated

randomize(int, min_value=5, max_value=5)                 # -> 5
randomize(None)                                          # -> None
type(randomize(dict[str, list[int]]))                    # -> <class 'dict'>
type(randomize(Annotated[int, "any metadata"]))          # -> <class 'int'>
randomize(object)                                        # -> raises: no randomizer for object
randomize(int, min_value="a")                            # -> raises: the randomizer refuses its parameter
```

**How the randomizer is found.** [`get_randomizer`](#get_randomizer) resolves `value_type` in the
active registry. The keyword arguments go to the randomizer that was found, so `randomize(int,
min_value=5)` is `randomize_int(min_value=5)`.

**What is injected.** A randomizer marked with
[`@value_type_name`](tools/README_RANDOMIZE_VALUE_TYPE_NAME.md) receives `value_type` itself under
the name it declared. That is how `randomize_list` learns the `list[int]` it has to build. An
argument you pass explicitly under that name wins.

**Which error you get.** A `RandomizeError` of the randomizer (a bad parameter, say) passes through
unchanged. Any other error is wrapped in `RANDOMIZE_RESOLVE_EXECUTION_FAILED_ERROR`, whose text
lists the target type, the randomizer, the keyword arguments and the signature the randomizer
accepts.

<details>
<summary>🔍 Under the hood</summary>

```python
def randomize(
    value_type: Any = None,
    **kwargs: Any,
) -> Any:
    # 1. Strip Annotated metadata
    value_type = unwrap_annotated(value_type)

    # 2. Filter out None value input
    if value_type is None:
        return None

    # 3. Resolve randomizer callable or raise error
    randomizer = get_randomizer(value_type)
    if randomizer is None:
        raise_randomizer_not_found(value_type)

    # 4. Inject value_type into kwargs via _value_type_name metadata (if present)
    param_name = getattr(randomizer, "_value_type_name", None)
    if param_name is not None:
        # noinspection PyTypeChecker
        # setdefault guarantees explicit user kwargs take precedence over automatic metadata injection
        kwargs.setdefault(param_name, value_type)

    # 5. Compute and return generated value wrapped in error safety
    try:
        return randomizer(**kwargs)

    # 6. Handle unexpected runtime execution failure
    except Exception as err:
        raise_randomizer_execution_failed(
            value_type=value_type,
            randomizer=randomizer,
            kwargs=kwargs,
            original_exception=err,
        )
```

</details>

> 💡 `None` and `Annotated[None, …]` give `None`, not an error: `None` is the "no type" value.

[▲ Back to top](#-table-of-contents)

---

### `get_randomizer`

Finds the randomizer for a type without calling it.

**Parameters:**
* `value_type` (*Any*, default `None`): A type, a generic alias, `Annotated[T, …]` or an instance
  whose class is looked up.

**Returns:**
* `Any`: The randomizer callable, or `None` when there is none or `value_type` is `None`.

**Raises:** nothing of its own.

**Example usage:**
```python
from typing import Annotated

get_randomizer(int).__name__                             # -> 'randomize_int'
get_randomizer(list[int]).__name__                       # -> 'randomize_list'
get_randomizer(5).__name__                               # -> 'randomize_int'
get_randomizer(Annotated[int, "meta"]).__name__          # -> 'randomize_int'
get_randomizer([int]).__name__                           # -> 'randomize_list'
get_randomizer(object)                                   # -> None
get_randomizer(None)                                     # -> None
```

**The order of the lookup.** The first step that matches decides: (1) the exact key, `list[int]`
itself; (2) the origin of a generic type, `list`; (3) the class of a value, so `5` gives `int`; (4)
the nearest registered base class. All steps run in the **active** registry, so a
[`LocalRegistry`](registry/README_RANDOMIZE_LOCAL_REGISTRY.md) is honoured.

**Why `Annotated` is looked through.** `Annotated[int, "meta"]` is looked up as `int`; the metadata
is ignored.

**An unhashable value.** A list or a dict cannot be a key, so step (1) is skipped for it instead of
failing; `[int]` is found through the class of the value, `list`.

<details>
<summary>🔍 Under the hood</summary>

```python
def get_randomizer(
    value_type: Any = None,
) -> Any:
    # 1. Strip Annotated metadata
    value_type = unwrap_annotated(value_type)

    # 2. Filter out None value
    if value_type is None:
        return None

    # 3. Retrieve the active registry (supporting local overrides via context or fallback)
    _RANDOMIZERS = get_current_registry()

    # 4. Direct key lookup (an unhashable value_type cannot be a key, so this step is skipped for it)
    try:
        if value_type in _RANDOMIZERS:
            return _RANDOMIZERS[value_type]
    except TypeError:
        pass

    # 5. Origin type lookup (for generic type hints like list[int], dict[str, Any])
    _origin = get_origin(value_type)
    if _origin is not None and _origin in _RANDOMIZERS:
        return _RANDOMIZERS[_origin]

    # 6. Value type lookup (resolves types via type(value_type))
    _value_type = type(value_type)
    if _value_type in _RANDOMIZERS:
        return _RANDOMIZERS[_value_type]

    # 7. Inheritance search (subclass lookup)
    if _RANDOMIZERS.has_subclasses():
        return _RANDOMIZERS.subclass_search(value_type)

    # 8. Not found
    return None
```

</details>

[▲ Back to top](#-table-of-contents)

---

### `bulk_randomizer`

Generates several values (or finds several randomizers) in one call.

**Parameters:**
* `get_randomizers` (*bool*, keyword-only, default `False`): Flag determining whether to return
  resolved generator callables (Callable) instead of executing value randomization.
* `*items` (*Any*): Types, or `(type, keyword mapping)` pairs; or a single `dict` of them.

**Returns:**
* `Any`: A tuple of values or randomizers, or a `dict` when one `dict` was passed.

**Raises:**
* `RandomizeError` (`RANDOMIZE_BULK_KWARGS_KEY_ERROR`): The keyword mapping of an item has a key
  that is not a `str`.
* `RandomizeError` (`RANDOMIZE_RESOLVE_NOT_FOUND_ERROR`): A type has no randomizer.
* `RandomizeError` (`RANDOMIZE_RESOLVE_EXECUTION_FAILED_ERROR`): A randomizer raised an error that
  is not a `RandomizeError`.

**Example usage:**
```python
bulk_randomizer(int, str, get_randomizers=True)[0].__name__          # -> 'randomize_int'
bulk_randomizer((int, {"min_value": 5, "max_value": 5}), (int, {"min_value": 6, "max_value": 6}))    # -> (5, 6)
bulk_randomizer({"a": (int, {"min_value": 1, "max_value": 1}), "b": (int, {"min_value": 2, "max_value": 2})})    # -> {'a': 1, 'b': 2}
bulk_randomizer()                                                    # -> ()
bulk_randomizer((int, {1: 2}))                                       # -> raises: a keyword name must be a str
```

**The two shapes of an item.** An item is a type (`int`), or a 2-tuple `(type, {keyword: value})`
whose second element is a mapping. Any other tuple is taken as the type itself and refused by
`randomize`.

**The two shapes of the call.** Several items give a tuple. **One** `dict` as the only argument
gives a `dict` with the same keys, each value an item.

<details>
<summary>🔍 Under the hood</summary>

```python
def bulk_randomizer(
    *items: Any,
    get_randomizers: bool = False,
) -> Any:
    # 1. Detect dictionary input variant (single argument that is a dict)
    if len(items) == 1 and isinstance(items[0], dict):
        return {
            name: process_item(item, get_randomizers=get_randomizers)
            for name, item in items[0].items()
        }

    # 2. Standard positional tuple variant
    return tuple(
        process_item(item, get_randomizers=get_randomizers)
        for item in items
    )
```

</details>

[▲ Back to top](#-table-of-contents)

---

### Errors of this package

| Error name | Card | Wraps | Raised by | When |
|---|---|---|---|---|
| `RANDOMIZE_RESOLVE_NOT_FOUND_ERROR` | `RandomizeError` | `KeyError` | `randomize`, `bulk_randomizer` | No randomizer exists for a type. |
| `RANDOMIZE_RESOLVE_EXECUTION_FAILED_ERROR` | `RandomizeError` | `the original exception` | `randomize`, `bulk_randomizer` | A randomizer raised an unexpected error. |
| `RANDOMIZE_BULK_KWARGS_KEY_ERROR` | `RandomizeError` | `TypeError` | `bulk_randomizer` | A keyword mapping has a key that is not a `str`. |

`get_randomizer` raises nothing of its own. A `RandomizeError` raised by the randomizer itself
surfaces unchanged from `randomize` and `bulk_randomizer`.

[⬅️ Back to main README](../README.md#-randomize--generate-a-value-for-a-type)
