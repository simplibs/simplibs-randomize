# 🗂️ `randomize/registry` — `RandomizersRegistry`

The registry of the library: a mapping from a type (or any hashable key) to the function that
generates a value for it. It has two tiers, **your overrides** first and the **built-in defaults**
after them. The global registry `RANDOMIZERS` is an instance of this class.

```python
from simplibs.randomize import RandomizersRegistry, RANDOMIZERS
```

| You want … | Use |
|---|---|
| to register a randomizer for the whole program | `RANDOMIZERS[key] = f` or `add_randomizer(key, f)` |
| a registry of your own, isolated from the global one | `RandomizersRegistry()` |
| a change that lasts only for a block of code | a [`LocalRegistry`](README_RANDOMIZE_LOCAL_REGISTRY.md) |

---

## A note on the lookup order

`registry[key]` looks in your overrides first and in the defaults second. A key you register for a
type that has a default (`int`) hides the default; removing your override brings the default back.

## A note on what can be removed

Only **overrides** can be removed. A default belongs to the library: `del registry[int]` raises
`RANDOMIZE_REGISTRY_DELETE_DEFAULT_ERROR`, and `registry.remove(int)` removes nothing and returns
`None`.

## A note on subclasses

A registration for a **class** is also stored in a separate subclass index. `get_randomizer` uses it
when a type has no exact match: a `Puppy(Dog)` gets the randomizer of the nearest registered base
class. Which class is "nearest" does not depend on the order of the registrations.

## A note on the mixins

The class is assembled from small mixins, one per concern (`MappingDunders`, `MappingMethods`,
`SubclassMethods`, `KeyCheckers`, `PublicHelpers`, `ContextualApi`) and from
[`RegistryBase`](README_RANDOMIZE_REGISTRY_BASE.md). The cards below show the code of each method
where it lives.

---

## 🧭 Table of Contents

* [`RandomizersRegistry`](#randomizersregistry)
* [`__getitem__`](#__getitem__)
* [`__setitem__`](#__setitem__)
* [`__delitem__`](#__delitem__)
* [`__contains__`](#__contains__)
* [`__iter__`](#__iter__)
* [`__len__`](#__len__)
* [`add`](#add)
* [`add_many`](#add_many)
* [`remove`](#remove)
* [`remove_many`](#remove_many)
* [`pop`](#pop)
* [`clear`](#clear)
* [`reset`](#reset)
* [`get_randomizer`](#get_randomizer)
* [`randomize`](#randomize)
* [`bulk_randomizer`](#bulk_randomizer)
* [`has_subclasses`](#has_subclasses)
* [`subclass_search`](#subclass_search)
* [`Key introspection`](#key-introspection)
* [Errors of this package](#errors-of-this-package)

[⬅️ Back to main README](../../README.md#-registry--registries-and-scoping)

---

### `RandomizersRegistry`

Creates an empty registry. The built-in defaults are read through it; they are not copied.

**Parameters:** none.

**Returns:**
* `RandomizersRegistry`: A registry with no overrides.

**Raises:** nothing of its own.

**Example usage:**
```python
from simplibs.randomize import ALL_DEFAULT

registry = RandomizersRegistry()
len(registry.get_users_keys())          # -> 0
registry[int] is ALL_DEFAULT[int]     # -> True
```

**Why a separate instance.** Two registries share nothing but the read-only defaults, so a test can
build its own and not touch `RANDOMIZERS`.

**Under the hood:**
```python
class RandomizersRegistry(
    MappingDunders,                 # Core MutableMapping dunder protocols (__getitem__, __setitem__, ...)
    MappingMethods,                 # Derived mapping operations built on dunders (clear, pop)
    SubclassMethods,                # Inheritance inspection and type hierarchy searches (subclass_search, has_subclasses)
    KeyCheckers,                     # Read-only introspection of keys across storage layers
    PublicHelpers,                 # High-level user interface actions (add, remove, reset)
    ContextualApi,                  # Context-bound execution wrappers for randomizer functions
    RegistryBase[K, V],             # Shared base class providing defaults and context manager support
):

    def __init__(
        self,
    ) -> None:
        super().__init__()
        self.__user_randomizers: dict[K, V] = {}
        self.__subclass_index: dict[K, V] = {}
```

[▲ Back to top](#-table-of-contents)

---

### `__getitem__`

`registry[key]`: the randomizer for the key, from your overrides or else from the defaults.

**Parameters:**
* `key` (*K*): Target key to look up.

**Returns:**
* `V`: The randomizer callable.

**Raises:**
* `RandomizeError` (`RANDOMIZE_REGISTRY_KEY_NOT_FOUND_ERROR`): The key is in no tier.

**Example usage:**
```python
registry = RandomizersRegistry()
registry[int].__name__                  # -> 'randomize_int'
registry[dict[str, int]]                # -> raises: only the exact key is looked up, no origin and no subclass
```

**Under the hood:**
```python
def __getitem__(
    self: "RandomizersRegistryProtocol",
    key: K
) -> V:
    if key in self._user_randomizers:
        return self._user_randomizers[key]
    if key in self._default_randomizers:
        return self._default_randomizers[key]
    raise_key_not_found(key)
```

[▲ Back to top](#-table-of-contents)

---

### `__setitem__`

`registry[key] = randomizer`: registers a randomizer under the key; a class key also goes into the
subclass index.

**Parameters:**
* `key` (*K*): Data type or lookup key to register under.
* `value` (*V*): Generator callable for randomizing values.

**Returns:**
* `None`: Nothing.

**Raises:**
* `RandomizeError` (`RANDOMIZE_REGISTRY_INVALID_KEY_ERROR`): The key is `None`.
* `RandomizeError` (`RANDOMIZE_REGISTRY_INVALID_RANDOMIZER_ERROR`): The randomizer is not callable.

**Example usage:**
```python
registry = RandomizersRegistry()
registry[str] = lambda **kwargs: "fixed"
registry[str]()                         # -> 'fixed'
registry[None] = lambda: 1              # -> raises: the key is None
registry[str] = "not callable"          # -> raises: the randomizer is not callable
```

**Under the hood:**
```python
def __setitem__(
    self: "RandomizersRegistryProtocol",
    key: K,
    value: V
) -> None:
    if key is None or not callable(value):
        validate_key_is_none(key)
        validate_value_is_not_callable(key, value)

    self._user_randomizers[key] = value
    if isinstance(key, type):
        self._subclass_index[key] = value
```

[▲ Back to top](#-table-of-contents)

---

### `__delitem__`

`del registry[key]`: removes your override of the key.

**Parameters:**
* `key` (*K*): Target key to remove.

**Returns:**
* `None`: Nothing.

**Raises:**
* `RandomizeError` (`RANDOMIZE_REGISTRY_DELETE_DEFAULT_ERROR`): The key is a built-in default that
  you have not overridden.
* `RandomizeError` (`RANDOMIZE_REGISTRY_KEY_NOT_FOUND_ERROR`): The key is in no tier.

**Example usage:**
```python
registry = RandomizersRegistry()
registry[str] = lambda **kwargs: "fixed"
del registry[str]
registry[str].__name__                  # -> 'randomize_str'
del registry[str]                       # -> raises: the key is a default, a default is not removed
```

**Under the hood:**
```python
def __delitem__(
    self: "RandomizersRegistryProtocol",
    key: K
) -> None:
    if key not in self._user_randomizers:
        validate_key_is_from_defaults(key)
        raise_key_not_found(key)

    self._user_randomizers.pop(key, None)
    self._subclass_index.pop(key, None)
```

> 💡 The errors are `KeyError`s too, so `except KeyError` works as for a dict.

[▲ Back to top](#-table-of-contents)

---

### `__contains__`

`key in registry`: whether the key is in your overrides or in the defaults.

**Parameters:**
* `key` (*object*): 

**Returns:**
* `bool`: `True` when the key is registered in any tier.

**Raises:** nothing of its own.

**Example usage:**
```python
registry = RandomizersRegistry()
int in registry                         # -> True
bytearray in registry                   # -> False
```

**Under the hood:**
```python
def __contains__(
    self: "RandomizersRegistryProtocol",
    key: object
) -> bool:
    return (
        key in self._user_randomizers
        or key in self._default_randomizers
    )
```

[▲ Back to top](#-table-of-contents)

---

### `__iter__`

`iter(registry)`: every key once, your overrides first.

**Returns:**
* `Iterator[K]`: An iterator over the keys.

**Raises:** nothing of its own.

**Example usage:**
```python
registry = RandomizersRegistry()
registry[bytearray] = lambda **kwargs: bytearray()
list(registry)[0]                       # -> <class 'bytearray'>
len(list(registry)) == len(registry)    # -> True
```

**Under the hood:**
```python
def __iter__(
    self: "RandomizersRegistryProtocol"
) -> Iterator[K]:
    seen: set[K] = set()
    for key in self._user_randomizers:
        seen.add(key)
        yield key

    for key in self._default_randomizers:
        if key not in seen:
            seen.add(key)
            yield key
```

[▲ Back to top](#-table-of-contents)

---

### `__len__`

`len(registry)`: the number of different keys in all tiers; a key in both tiers counts once.

**Returns:**
* `int`: The number of keys.

**Raises:** nothing of its own.

**Example usage:**
```python
registry = RandomizersRegistry()
len(registry)                           # -> 27
registry[int] = lambda **kwargs: 0
registry[bytearray] = lambda **kwargs: bytearray()
len(registry)                           # -> 28
```

**Under the hood:**
```python
def __len__(
    self: "RandomizersRegistryProtocol"
) -> int:
    return len(
        set(self._user_randomizers) |
        set(self._default_randomizers)
    )
```

[▲ Back to top](#-table-of-contents)

---

### `add`

Registers a randomizer; the same as `registry[key] = randomizer`.

**Parameters:**
* `key` (*K*): Data type or lookup key to register the randomizer under.
* `value` (*V*): Generator callable returning values.

**Returns:**
* `None`: Nothing.

**Raises:**
* `RandomizeError` (`RANDOMIZE_REGISTRY_INVALID_KEY_ERROR`): The key is `None`.
* `RandomizeError` (`RANDOMIZE_REGISTRY_INVALID_RANDOMIZER_ERROR`): The randomizer is not callable.

**Example usage:**
```python
registry = RandomizersRegistry()
registry.add(str, lambda **kwargs: "fixed")
registry[str]()                         # -> 'fixed'
```

**Under the hood:**
```python
def add(
    self: "RandomizersRegistryProtocol",
    key: K,
    value: V
) -> None:
    self[key] = value
```

[▲ Back to top](#-table-of-contents)

---

### `add_many`

Registers a whole mapping of randomizers.

**Parameters:**
* `mapping` (*Mapping[K, V]*): Dictionary or Mapping of (key, generator) pairs.

**Returns:**
* `None`: Nothing.

**Raises:**
* `RandomizeError` (`RANDOMIZE_REGISTRY_INVALID_KEY_ERROR`): The key is `None`.
* `RandomizeError` (`RANDOMIZE_REGISTRY_INVALID_RANDOMIZER_ERROR`): The randomizer is not callable.

**Example usage:**
```python
registry = RandomizersRegistry()
registry.add_many({int: lambda **kwargs: 1, str: lambda **kwargs: "a"})
registry[int](), registry[str]()        # -> (1, 'a')
registry.add_many({bytes: lambda **kwargs: b"", float: "no"})    # -> raises: the second randomizer is not callable
registry.has_user_override(bytes)       # -> True
```

**Not all or nothing.** The pairs are registered one by one, in order. The first invalid pair
raises, and the pairs before it stay registered.

**Under the hood:**
```python
def add_many(
    self: "RandomizersRegistryProtocol",
    mapping: Mapping[K, V]
) -> None:
    self.update(mapping)
```

[▲ Back to top](#-table-of-contents)

---

### `remove`

Removes your override of a key and returns it; never raises.

**Parameters:**
* `key` (*K*): Data type or lookup key to be removed.

**Returns:**
* `V | None`: The previously registered callable, or None if the key was not found.

**Raises:** nothing of its own.

**Example usage:**
```python
registry = RandomizersRegistry()
registry[str] = lambda **kwargs: "fixed"
registry.remove(str)() == "fixed"       # -> True
registry.remove(str)                    # -> None
registry.remove(int)                    # -> None
```

**Why `None` for a default.** A default is not an override, so there is nothing to remove, and
`remove` does not complain. Use `del registry[key]` or `pop` when a missing key should be an error.

**Under the hood:**
```python
def remove(
    self: "RandomizersRegistryProtocol",
    key: K
) -> V | None:
    return self.pop(key, None)
```

[▲ Back to top](#-table-of-contents)

---

### `remove_many`

Removes your overrides of many keys; keys that are not overrides are skipped.

**Parameters:**
* `keys` (*Iterable[K]*): Collection or iterable of keys to remove.

**Returns:**
* `None`: Nothing.

**Raises:** nothing of its own.

**Example usage:**
```python
registry = RandomizersRegistry()
registry.add_many({int: lambda **kwargs: 1, str: lambda **kwargs: "a"})
registry.remove_many([int, str, bytearray])
registry.get_users_keys()               # -> ()
```

**Under the hood:**
```python
def remove_many(
    self: "RandomizersRegistryProtocol",
    keys: Iterable[K]
) -> None:
    for key in keys:
        self.pop(key, None)
```

[▲ Back to top](#-table-of-contents)

---

### `pop`

Removes your override of a key and returns it; with `default` a missing key gives the default.

**Parameters:**
* `key` (*K*): Target key to pop from the registry.
* `default` (*Any*, default `UNSET`): Value to return when the key is not an override. Without it a
  missing key raises.

**Returns:**
* `V`: The associated randomizer callable or default value.

**Raises:**
* `RandomizeError` (`RANDOMIZE_REGISTRY_POP_NOT_FOUND_ERROR`): The key is not an override and no
  `default` was given.

**Example usage:**
```python
registry = RandomizersRegistry()
registry[str] = lambda **kwargs: "fixed"
registry.pop(str)() == "fixed"          # -> True
registry.pop(str, "gone")               # -> 'gone'
registry.pop(int, "default stays")      # -> 'default stays'
registry.pop(str)                       # -> raises: nothing to pop
```

**Only overrides.** A built-in default is not an override, so popping `int` behaves like popping a
key that is not there: it raises without `default`, and returns `default` with it. Nothing is
removed.

**Under the hood:**
```python
def pop(
    self: "RandomizersRegistryProtocol",
    key: K,
    default: Any = UNSET
) -> V:
    try:
        value = self[key]
        del self[key]
        return value
    except KeyError:
        if default is UNSET:
            raise_pop_key_not_found(key)
        return default
```

[▲ Back to top](#-table-of-contents)

---

### `clear`

Removes all your overrides and the subclass index. The defaults are not touched.

**Returns:**
* `None`: Nothing.

**Raises:** nothing of its own.

**Example usage:**
```python
registry = RandomizersRegistry()
registry.add_many({int: lambda **kwargs: 1, bytearray: lambda **kwargs: bytearray()})
registry.clear()
registry.get_users_keys()               # -> ()
len(registry)                           # -> 27
```

**Under the hood:**
```python
def clear(
    self: "RandomizersRegistryProtocol"
) -> None:
    self._user_randomizers.clear()
    self._subclass_index.clear()
```

[▲ Back to top](#-table-of-contents)

---

### `reset`

The same as `clear()`, under the name that reads well at the module level (`reset_randomizers()`).

**Returns:**
* `None`: Nothing.

**Raises:** nothing of its own.

**Example usage:**
```python
registry = RandomizersRegistry()
registry[int] = lambda **kwargs: 1
registry.reset()
registry.has_user_override(int)         # -> False
```

**Under the hood:**
```python
def reset(
    self: "RandomizersRegistryProtocol"
) -> None:
    self.clear()
```

[▲ Back to top](#-table-of-contents)

---

### `get_randomizer`

Finds the randomizer for a type as this registry would, whichever registry is active outside.

**Parameters:**
* `value_type` (*Any*, default `None`): A type, a generic alias, or an instance to find a randomizer
  for.

**Returns:**
* `Any`: The randomizer, or `None` when there is none or `value_type` is `None`.

**Raises:** nothing of its own.

**Example usage:**
```python
registry = RandomizersRegistry()
registry[str] = lambda **kwargs: "fixed"
registry.get_randomizer(str)()          # -> 'fixed'
get_randomizer(str)().__class__         # -> <class 'str'>
```

**Why it activates itself.** The method runs
[`get_randomizer`](../README_RANDOMIZE_FUNCTIONS.md#get_randomizer) inside `with self:`. Within that
block this registry is the active one, so even the nested lookups (`list[str]`, a `Union`) use it.

**Under the hood:**
```python
def get_randomizer(
    self: "AbstractContextManager",
    value_type: Any = None
) -> Any:
    from .....get_randomizer import get_randomizer
    with self:
        return get_randomizer(value_type)
```

[▲ Back to top](#-table-of-contents)

---

### `randomize`

Generates a value of a type with this registry active.

**Parameters:**
* `value_type` (*Any*, default `None`): Target data type hint, class, or type construct (e.g., int,
  str, dict[str, int], Union[int, str]). **kwargs: Additional keyword parameters passed directly to
  the resolved randomizer.
* `**kwargs` (*Any*): Keyword arguments for the randomizer that is found.

**Returns:**
* `Any`: The generated value, or `None` when `value_type` is `None`.

**Raises:**
* `RandomizeError` (`RANDOMIZE_RESOLVE_NOT_FOUND_ERROR`): No randomizer exists for the type.
* `RandomizeError` (`RANDOMIZE_RESOLVE_EXECUTION_FAILED_ERROR`): The randomizer raised something
  that is not a `RandomizeError`.

**Example usage:**
```python
registry = RandomizersRegistry()
registry[int] = lambda **kwargs: 7
registry.randomize(int)                         # -> 7
registry.randomize(list[int], min_length=2, max_length=2)   # -> [7, 7]
type(randomize(int))                            # -> <class 'int'>
```

**A registry that is not active.** `registry.randomize(...)` uses `registry`, while the plain
`randomize(...)` outside uses the global one. The registry is active only for the duration of the
call.

**Under the hood:**
```python
def randomize(
    self: "AbstractContextManager",
    value_type: Any = None,
    **kwargs: Any
) -> Any:
    from .....randomize import randomize
    with self:
        return randomize(value_type, **kwargs)
```

[▲ Back to top](#-table-of-contents)

---

### `bulk_randomizer`

Runs [`bulk_randomizer`](../README_RANDOMIZE_FUNCTIONS.md#bulk_randomizer) with this registry
active.

**Parameters:**
* `get_randomizers` (*bool*, keyword-only, default `False`): Flag determining whether to return
  resolved generator callables (Callable) instead of executing value randomization.
* `*items` (*Any*): One or more target specifications. Each item can be either a target data type
  hint, or a 2-tuple of `(value_type, kwargs_mapping)`. If a single dictionary argument is provided,
  the result is returned as a dictionary preserving the original keys (with dictionary values
  formatted as type hints or 2-tuples).

**Returns:**
* `Any`: A tuple of values (or of randomizers), or a dict when one `dict` was passed.

**Raises:**
* `RandomizeError` (`RANDOMIZE_BULK_KWARGS_KEY_ERROR`): A keyword mapping has a key that is not a
  `str`.
* `RandomizeError` (`RANDOMIZE_RESOLVE_NOT_FOUND_ERROR`): A type has no randomizer.

**Example usage:**
```python
registry = RandomizersRegistry()
registry[int] = lambda **kwargs: 7
registry.bulk_randomizer(int, int)                          # -> (7, 7)
registry.bulk_randomizer({"a": int, "b": int})              # -> {'a': 7, 'b': 7}
[f.__name__ for f in registry.bulk_randomizer(int, str, get_randomizers=True)]    # -> ['<lambda>', 'randomize_str']
```

**Under the hood:**
```python
def bulk_randomizer(
    self: "AbstractContextManager",
    *items: Any,
    get_randomizers: bool = False
) -> Any:
    from .....bulk_randomizer import bulk_randomizer
    with self:
        return bulk_randomizer(*items, get_randomizers=get_randomizers)
```

[▲ Back to top](#-table-of-contents)

---

### `has_subclasses`

Whether any class is registered in the subclass index.

**Returns:**
* `bool`: Nothing.

**Raises:** nothing of its own.

**Example usage:**
```python
registry = RandomizersRegistry()
registry.has_subclasses()               # -> False
registry[bytearray] = lambda **kwargs: bytearray()
registry.has_subclasses()               # -> True
```

**Under the hood:**
```python
def has_subclasses(
    self: "RandomizersRegistryProtocol"
) -> bool:
    return bool(self._subclass_index)
```

[▲ Back to top](#-table-of-contents)

---

### `subclass_search`

Finds the randomizer of the nearest registered base class of a class.

**Parameters:**
* `value_type` (*Any*): Target class or type to check against registered base classes.

**Returns:**
* `V | None`: The randomizer, or `None` when `value_type` is not a class or has no registered base.

**Raises:** nothing of its own.

**Example usage:**
```python
class Animal: ...
class Dog(Animal): ...
class Puppy(Dog): ...

registry = RandomizersRegistry()
registry[Dog] = lambda **kwargs: "dog"
registry[Animal] = lambda **kwargs: "animal"
registry.subclass_search(Puppy)()       # -> 'dog'
registry.subclass_search(int)           # -> None
registry.subclass_search(5)             # -> None
```

**The nearest base class wins.** The base classes are tried in the order of `__mro__`, so `Dog`
beats `Animal` whichever was registered first. A class that is only a *virtual* subclass
(`ABC.register`) is found afterwards, through `issubclass`.

<details>
<summary>🔍 Under the hood</summary>

```python
def subclass_search(
    self: "RandomizersRegistryProtocol",
    value_type: Any
) -> V | None:
    if not isinstance(value_type, type):
        return None

    # 1. The nearest registered base class in the MRO wins
    for base_type in value_type.__mro__:
        if base_type in self._subclass_index:
            return self._subclass_index[base_type]

    # 2. Virtual subclasses (ABC.register) are not part of the MRO
    for base_type, randomizer in self._subclass_index.items():
        if issubclass(value_type, base_type):
            return randomizer

    return None
```

</details>

[▲ Back to top](#-table-of-contents)

---

### `Key introspection`

Five read-only methods that show where the keys of the registry are stored.

| Method | Returns |
|---|---|
| `get_default_keys()` | `tuple` of the keys of the built-in defaults |
| `get_users_keys()` | `tuple` of the keys you registered |
| `get_subclass_keys()` | `tuple` of the keys in the subclass index (the class keys) |
| `has_user_override(key)` | `bool`: whether `key` is one of your overrides |
| `get_keys_overview()` | `dict` of the three tuples above, under `"defaults"`, `"user_overrides"` and `"subclass_index"` |

**Raises:** nothing of its own.

**Example usage:**
```python
registry = RandomizersRegistry()
registry[bytearray] = lambda **kwargs: bytearray()
registry.get_users_keys()                       # -> (<class 'bytearray'>,)
registry.has_user_override(bytearray)           # -> True
registry.has_user_override(int)                 # -> False
list(registry.get_keys_overview())              # -> ['user_overrides', 'subclass_index', 'defaults']
len(registry.get_default_keys())                # -> 27
```

<details>
<summary>🔍 Under the hood</summary>

```python
def get_default_keys(
    self: "RandomizersRegistryProtocol"
) -> tuple[Any, ...]:
    return tuple(self._default_randomizers.keys())

def get_users_keys(
    self: "RandomizersRegistryProtocol"
) -> tuple[Any, ...]:
    return tuple(self._user_randomizers.keys())

def get_subclass_keys(
    self: "RandomizersRegistryProtocol"
) -> tuple[Any, ...]:
    return tuple(self._subclass_index.keys())

def has_user_override(
    self: "RandomizersRegistryProtocol",
    key: K
) -> bool:
    return key in self._user_randomizers

def get_keys_overview(
    self: "RandomizersRegistryProtocol"
) -> dict[str, tuple[Any, ...]]:
    return {
        "user_overrides": tuple(self._user_randomizers.keys()),
        "subclass_index": tuple(self._subclass_index.keys()),
        "defaults": tuple(self._default_randomizers.keys()),
    }
```

</details>

[▲ Back to top](#-table-of-contents)

---

### Errors of this package

| Error name | Card | Wraps | Raised by | When |
|---|---|---|---|---|
| `RANDOMIZE_REGISTRY_INVALID_KEY_ERROR` | `RandomizeError` | `ValueError` | `__setitem__`, `add`, `add_many` | The key is `None`. |
| `RANDOMIZE_REGISTRY_INVALID_RANDOMIZER_ERROR` | `RandomizeError` | `TypeError` | `__setitem__`, `add`, `add_many` | The randomizer is not callable. |
| `RANDOMIZE_REGISTRY_KEY_NOT_FOUND_ERROR` | `RandomizeError` | `KeyError` | `__getitem__`, `__delitem__` | The key is in no tier. |
| `RANDOMIZE_REGISTRY_DELETE_DEFAULT_ERROR` | `RandomizeError` | `KeyError` | `__delitem__` | The key is a built-in default. |
| `RANDOMIZE_REGISTRY_POP_NOT_FOUND_ERROR` | `RandomizeError` | `KeyError` | `pop` | The key is not an override and no default was given. |
| `RANDOMIZE_RESOLVE_NOT_FOUND_ERROR` | `RandomizeError` | `KeyError` | `randomize`, `bulk_randomizer` | No randomizer exists for a type. |
| `RANDOMIZE_RESOLVE_EXECUTION_FAILED_ERROR` | `RandomizeError` | `the original exception` | `randomize` | A randomizer raised an unexpected error. |
| `RANDOMIZE_BULK_KWARGS_KEY_ERROR` | `RandomizeError` | `TypeError` | `bulk_randomizer` | A keyword mapping has a key that is not a `str`. |

[⬅️ Back to main README](../../README.md#-registry--registries-and-scoping)
