# 🗂️ `randomize/registry` — `LocalRegistry`

A registry for a **limited time**: what you register in it is visible inside a `with` block and is
gone afterwards. It has three tiers: **local overrides**, then the **global overrides** of
`RANDOMIZERS`, then the **built-in defaults**.

```python
from simplibs.randomize import LocalRegistry
```

| You want … | Use |
|---|---|
| a different randomizer for a few lines of code, a test or one request | `with LocalRegistry() as registry:` |
| a randomizer for the whole program | [`RANDOMIZERS`](README_RANDOMIZE_RANDOMIZERS_REGISTRY.md) |

---

## A note on the three tiers

`registry[key]` looks in the local overrides, then in the global ones, then in the defaults.
Everything you write goes to the **local** tier. The global tier is **read live**, not copied: a
randomizer added to `RANDOMIZERS` while the block is open is seen at once.

## A note on what a local registry cannot do

It cannot delete a global override or a default: `del registry[key]` for such a key raises
`RANDOMIZE_REGISTRY_DELETE_GLOBAL_ERROR` or `RANDOMIZE_REGISTRY_DELETE_DEFAULT_ERROR`. It only takes
back what it added itself. To hide a global override for a while, register your own randomizer for
the key.

## A note on one instance and many threads

One `LocalRegistry` can be entered by several threads or asyncio tasks at the same time. Each of
them sees the registry as active only inside its own `with` block
([how](README_RANDOMIZE_REGISTRY_BASE.md#__enter__)).

---

## 🧭 Table of Contents

* [`LocalRegistry`](#localregistry)
* [`__getitem__`](#__getitem__)
* [`__setitem__`](#__setitem__)
* [`__delitem__`](#__delitem__)
* [`__contains__`](#__contains__)
* [`__iter__`](#__iter__)
* [`__len__`](#__len__)
* [`pop`](#pop)
* [`clear`](#clear)
* [`has_subclasses`](#has_subclasses)
* [`subclass_search`](#subclass_search)
* [`Key introspection`](#key-introspection)
* [`Shared with RandomizersRegistry`](#shared-with-randomizersregistry)
* [Errors of this package](#errors-of-this-package)

[⬅️ Back to main README](../../README.md#-registry--registries-and-scoping)

---

### `LocalRegistry`

Creates a local registry that reads the global overrides and has an empty local tier of its own.

**Parameters:** none.

**Returns:**
* `LocalRegistry`: A registry with no local overrides.

**Raises:** nothing of its own.

**Example usage:**
```python
registry = LocalRegistry()
registry.get_local_users_keys()            # -> ()
registry[int].__name__                     # -> 'randomize_int'

with LocalRegistry() as scoped:
    scoped[int] = lambda **kwargs: 7
    randomize(int)                         # -> 7
randomize(int) == 7                        # -> False
```

**Why a block.** Entering the registry makes it the active one for `randomize()`, `get_randomizer()`
and every nested call. Leaving it restores the previous registry, even when the block raises.

**Under the hood:**
```python
class LocalRegistry(
    MappingDunders,                 # Core MutableMapping dunder protocols with multi-tier fallback
    MappingMethods,                 # Derived local mapping operations built on dunders (clear, pop)
    SubclassMethods,                # Cascading inheritance inspection across local and global layers
    KeyCheckers,                     # Read-only dual-layer introspection of keys and storage tiers
    PublicHelpers,                 # High-level user interface actions for local scopes (add, remove, reset)
    ContextualApi,                  # Context-bound execution wrappers for randomizer functions
    RegistryBase[K, V],             # Shared base class providing defaults and context manager support
):

    def __init__(
        self,
    ) -> None:
        super().__init__()
        from ..RANDOMIZERS import RANDOMIZERS
        self.__global_user_randomizers: dict = RANDOMIZERS._user_randomizers
        self.__global_subclass_index: dict = RANDOMIZERS._subclass_index
        self._local_user_randomizers: dict = {}
        self._local_subclass_index: dict = {}
```

[▲ Back to top](#-table-of-contents)

---

### `__getitem__`

`registry[key]`: the randomizer from the local overrides, else from the global ones, else from the
defaults.

**Parameters:**
* `key` (*K*): Target key to look up.

**Returns:**
* `V`: The randomizer callable.

**Raises:**
* `RandomizeError` (`RANDOMIZE_REGISTRY_KEY_NOT_FOUND_ERROR`): The key is in no tier.

**Example usage:**
```python
RANDOMIZERS[bytearray] = lambda **kwargs: bytearray(b"global")
registry = LocalRegistry()
registry[bytearray]()                       # -> bytearray(b'global')
registry[bytearray] = lambda **kwargs: bytearray(b"local")
registry[bytearray]()                       # -> bytearray(b'local')
RANDOMIZERS[bytearray]()                    # -> bytearray(b'global')
```

**Under the hood:**
```python
def __getitem__(
    self: "LocalRegistryProtocol",
    key: K
) -> V:
    if key in self._local_user_randomizers:
        return self._local_user_randomizers[key]
    if key in self._global_user_randomizers:
        return self._global_user_randomizers[key]
    if key in self._default_randomizers:
        return self._default_randomizers[key]
    raise_key_not_found(key)
```

[▲ Back to top](#-table-of-contents)

---

### `__setitem__`

`registry[key] = randomizer`: registers in the **local** tier only; the global registry is never
changed.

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
registry = LocalRegistry()
registry[str] = lambda **kwargs: "local"
registry[str]()                             # -> 'local'
str in RANDOMIZERS._user_randomizers        # -> False
registry[None] = lambda: 1                  # -> raises: the key is None
```

**Under the hood:**
```python
def __setitem__(
    self: "LocalRegistryProtocol",
    key: K,
    value: V
) -> None:
    if key is None or not callable(value):
        validate_key_is_none(key)
        validate_value_is_not_callable(key, value)

    self._local_user_randomizers[key] = value
    if isinstance(key, type):
        self._local_subclass_index[key] = value
```

[▲ Back to top](#-table-of-contents)

---

### `__delitem__`

`del registry[key]`: takes back a randomizer that was registered in this local registry.

**Parameters:**
* `key` (*K*): Target key to remove.

**Returns:**
* `None`: Nothing.

**Raises:**
* `RandomizeError` (`RANDOMIZE_REGISTRY_DELETE_GLOBAL_ERROR`): The key is one of the **global**
  overrides; a local registry cannot delete it.
* `RandomizeError` (`RANDOMIZE_REGISTRY_DELETE_DEFAULT_ERROR`): The key is a built-in default that
  is not overridden locally.
* `RandomizeError` (`RANDOMIZE_REGISTRY_KEY_NOT_FOUND_ERROR`): The key is in no tier.

**Example usage:**
```python
RANDOMIZERS[bytearray] = lambda **kwargs: bytearray()
registry = LocalRegistry()
registry[str] = lambda **kwargs: "local"
del registry[str]
registry[str].__name__                      # -> 'randomize_str'
del registry[bytearray]                     # -> raises: a global override is not deleted by a local registry
del registry[int]                           # -> raises: a default is not deleted
```

**Under the hood:**
```python
def __delitem__(
    self: "LocalRegistryProtocol",
    key: K
) -> None:
    if key not in self._local_user_randomizers:
        validate_key_is_from_globals(key)
        validate_key_is_from_defaults(key)
        raise_key_not_found(key)

    self._local_user_randomizers.pop(key, None)
    self._local_subclass_index.pop(key, None)
```

> 💡 The errors are `KeyError`s too.

[▲ Back to top](#-table-of-contents)

---

### `__contains__`

`key in registry`: whether the key is in any of the three tiers.

**Parameters:**
* `key` (*object*): 

**Returns:**
* `bool`: `True` when the key is registered in any tier.

**Raises:** nothing of its own.

**Example usage:**
```python
registry = LocalRegistry()
int in registry                             # -> True
bytearray in registry                       # -> False
registry[bytearray] = lambda **kwargs: bytearray()
bytearray in registry                       # -> True
```

**Under the hood:**
```python
def __contains__(
    self: "LocalRegistryProtocol",
    key: object
) -> bool:
    return (
        key in self._local_user_randomizers
        or key in self._global_user_randomizers
        or key in self._default_randomizers
    )
```

[▲ Back to top](#-table-of-contents)

---

### `__iter__`

`iter(registry)`: every key once, in the order local, global, defaults.

**Returns:**
* `Iterator[K]`: An iterator over the keys.

**Raises:** nothing of its own.

**Example usage:**
```python
RANDOMIZERS[bytearray] = lambda **kwargs: bytearray()
registry = LocalRegistry()
registry[int] = lambda **kwargs: 1
list(registry)[:2]                          # -> [<class 'int'>, <class 'bytearray'>]
```

<details>
<summary>🔍 Under the hood</summary>

```python
def __iter__(
    self: "LocalRegistryProtocol"
) -> Iterator[K]:
    seen: set[K] = set()
    for key in self._local_user_randomizers:
        seen.add(key)
        yield key

    for key in self._global_user_randomizers:
        if key not in seen:
            seen.add(key)
            yield key

    for key in self._default_randomizers:
        if key not in seen:
            seen.add(key)
            yield key
```

</details>

[▲ Back to top](#-table-of-contents)

---

### `__len__`

`len(registry)`: the number of different keys in all three tiers.

**Returns:**
* `int`: The number of keys.

**Raises:** nothing of its own.

**Example usage:**
```python
registry = LocalRegistry()
len(registry)                               # -> 27
registry[int] = lambda **kwargs: 1
registry[bytearray] = lambda **kwargs: bytearray()
len(registry)                               # -> 28
```

**Under the hood:**
```python
def __len__(
    self: "LocalRegistryProtocol"
) -> int:
    return len(
        set(self._local_user_randomizers) |
        set(self._global_user_randomizers) |
        set(self._default_randomizers)
    )
```

[▲ Back to top](#-table-of-contents)

---

### `pop`

Takes back a local override and returns it; with `default` a missing key gives the default.

**Parameters:**
* `key` (*K*): Target key to pop from the local registry.
* `default` (*Any*, default `UNSET`): Value to return when the key is not a local override. Without
  it a missing key raises.

**Returns:**
* `V`: The associated randomizer callable or default value.

**Raises:**
* `RandomizeError` (`RANDOMIZE_REGISTRY_POP_NOT_FOUND_ERROR`): The key is not a local override and
  no `default` was given; a global override and a default count as "not a local override".

**Example usage:**
```python
RANDOMIZERS[bytearray] = lambda **kwargs: bytearray()
registry = LocalRegistry()
registry[str] = lambda **kwargs: "local"
registry.pop(str)() == "local"              # -> True
registry.pop(bytearray, "not local")        # -> 'not local'
registry.pop(bytearray)                     # -> raises: it is a global override
```

**Under the hood:**
```python
def pop(
    self: "LocalRegistryProtocol",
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

Removes everything registered in this local registry. The global overrides and the defaults are not
touched.

**Returns:**
* `None`: Nothing.

**Raises:** nothing of its own.

**Example usage:**
```python
RANDOMIZERS[bytearray] = lambda **kwargs: bytearray()
registry = LocalRegistry()
registry[int] = lambda **kwargs: 1
registry.clear()
registry.get_local_users_keys()             # -> ()
bytearray in registry                       # -> True
```

**Under the hood:**
```python
def clear(
    self: "LocalRegistryProtocol"
) -> None:
    self._local_user_randomizers.clear()
    self._local_subclass_index.clear()
```

[▲ Back to top](#-table-of-contents)

---

### `has_subclasses`

Whether any class is registered in the local or the global subclass index.

**Returns:**
* `bool`: Nothing.

**Raises:** nothing of its own.

**Example usage:**
```python
registry = LocalRegistry()
registry.has_subclasses()                   # -> False
registry[bytearray] = lambda **kwargs: bytearray()
registry.has_subclasses()                   # -> True
```

**Under the hood:**
```python
def has_subclasses(
    self: "LocalRegistryProtocol"
) -> bool:
    return (
        bool(self._local_subclass_index)
        or bool(self._global_subclass_index)
    )
```

[▲ Back to top](#-table-of-contents)

---

### `subclass_search`

Finds the randomizer of the nearest registered base class, searching the local and the global tier.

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

RANDOMIZERS[Dog] = lambda **kwargs: "global dog"
registry = LocalRegistry()
registry[Animal] = lambda **kwargs: "local animal"
registry.subclass_search(Puppy)()           # -> 'global dog'
registry.subclass_search(Animal)()          # -> 'local animal'
registry[Dog] = lambda **kwargs: "local dog"
registry.subclass_search(Puppy)()           # -> 'local dog'
```

**Nearest first, then local.** The nearest base class in the `__mro__` wins. A local registration
beats a global one only for the **same** class: a local `Animal` does not beat a global `Dog` for a
`Puppy`, because `Dog` is nearer.

<details>
<summary>🔍 Under the hood</summary>

```python
def subclass_search(
    self: "LocalRegistryProtocol",
    value_type: Any
) -> V | None:
    if not isinstance(value_type, type):
        return None

    # 1. The nearest registered base class in the MRO wins; on the same class, local beats global
    for base_type in value_type.__mro__:
        if base_type in self._local_subclass_index:
            return self._local_subclass_index[base_type]
        if base_type in self._global_subclass_index:
            return self._global_subclass_index[base_type]

    # 2. Virtual subclasses (ABC.register) are not part of the MRO: local first, then global
    for base_type, randomizer in self._local_subclass_index.items():
        if issubclass(value_type, base_type):
            return randomizer

    for base_type, randomizer in self._global_subclass_index.items():
        if issubclass(value_type, base_type):
            return randomizer

    return None
```

</details>

[▲ Back to top](#-table-of-contents)

---

### `Key introspection`

Eight read-only methods that show where the keys are stored.

| Method | Returns |
|---|---|
| `get_default_keys()` | `tuple` of the keys of the built-in defaults |
| `get_global_users_keys()` | `tuple` of the global overrides |
| `get_global_subclass_keys()` | `tuple` of the class keys of the global subclass index |
| `get_local_users_keys()` | `tuple` of the local overrides |
| `get_local_subclass_keys()` | `tuple` of the class keys of the local subclass index |
| `has_global_user_override(key)` | `bool`: whether `key` is a global override |
| `has_local_user_override(key)` | `bool`: whether `key` is a local override |
| `get_keys_overview()` | `dict` of the five tuples, under `"local_user_overrides"`, `"local_subclass_index"`, `"global_user_overrides"`, `"global_subclass_index"` and `"defaults"` |

**Raises:** nothing of its own.

**Example usage:**
```python
RANDOMIZERS[bytearray] = lambda **kwargs: bytearray()
registry = LocalRegistry()
registry[int] = lambda **kwargs: 1
registry.get_local_users_keys()             # -> (<class 'int'>,)
registry.get_global_users_keys()            # -> (<class 'bytearray'>,)
registry.has_local_user_override(bytearray) # -> False
registry.has_global_user_override(bytearray) # -> True
list(registry.get_keys_overview())          # -> ['local_user_overrides', 'local_subclass_index', 'global_user_overrides', 'global_subclass_index', 'defaults']
```

<details>
<summary>🔍 Under the hood</summary>

```python
def get_default_keys(
    self: "LocalRegistryProtocol"
) -> tuple[Any, ...]:
    return tuple(self._default_randomizers.keys())

def get_global_users_keys(
    self: "LocalRegistryProtocol"
) -> tuple[Any, ...]:
    return tuple(self._global_user_randomizers.keys())

def get_global_subclass_keys(
    self: "LocalRegistryProtocol"
) -> tuple[Any, ...]:
    return tuple(self._global_subclass_index.keys())

def get_local_users_keys(
    self: "LocalRegistryProtocol"
) -> tuple[Any, ...]:
    return tuple(self._local_user_randomizers.keys())

def get_local_subclass_keys(
    self: "LocalRegistryProtocol"
) -> tuple[Any, ...]:
    return tuple(self._local_subclass_index.keys())

def has_global_user_override(
    self: "LocalRegistryProtocol",
    key: K
) -> bool:
    return key in self._global_user_randomizers

def has_local_user_override(
    self: "LocalRegistryProtocol",
    key: K
) -> bool:
    return key in self._local_user_randomizers

def get_keys_overview(
    self: "LocalRegistryProtocol"
) -> dict[str, tuple[Any, ...]]:
    return {
        "local_user_overrides": tuple(self._local_user_randomizers.keys()),
        "local_subclass_index": tuple(self._local_subclass_index.keys()),
        "global_user_overrides": tuple(self._global_user_randomizers.keys()),
        "global_subclass_index": tuple(self._global_subclass_index.keys()),
        "defaults": tuple(self._default_randomizers.keys()),
    }
```

</details>

[▲ Back to top](#-table-of-contents)

---

### `Shared with RandomizersRegistry`

These methods are the same code as in
[`RandomizersRegistry`](README_RANDOMIZE_RANDOMIZERS_REGISTRY.md); here they work on the local tier.

| Method | Here |
|---|---|
| [`add`](README_RANDOMIZE_RANDOMIZERS_REGISTRY.md#add), [`add_many`](README_RANDOMIZE_RANDOMIZERS_REGISTRY.md#add_many) | register in the local tier |
| [`remove`](README_RANDOMIZE_RANDOMIZERS_REGISTRY.md#remove), [`remove_many`](README_RANDOMIZE_RANDOMIZERS_REGISTRY.md#remove_many) | take back local overrides only; a global override or a default stays and the call returns `None` |
| [`reset`](README_RANDOMIZE_RANDOMIZERS_REGISTRY.md#reset) | the same as `clear()`: empties the local tier |
| [`get_randomizer`](README_RANDOMIZE_RANDOMIZERS_REGISTRY.md#get_randomizer), [`randomize`](README_RANDOMIZE_RANDOMIZERS_REGISTRY.md#randomize), [`bulk_randomizer`](README_RANDOMIZE_RANDOMIZERS_REGISTRY.md#bulk_randomizer) | run with this registry active |

**Example usage:**
```python
RANDOMIZERS[bytearray] = lambda **kwargs: bytearray(b"global")
registry = LocalRegistry()
registry.add(int, lambda **kwargs: 7)
registry.remove(bytearray)                  # -> None
registry.randomize(int)                     # -> 7
bytearray in registry                       # -> True
registry.reset()
registry.has_local_user_override(int)       # -> False
```

[▲ Back to top](#-table-of-contents)

---

### Errors of this package

| Error name | Card | Wraps | Raised by | When |
|---|---|---|---|---|
| `RANDOMIZE_REGISTRY_INVALID_KEY_ERROR` | `RandomizeError` | `ValueError` | `__setitem__`, `add`, `add_many` | The key is `None`. |
| `RANDOMIZE_REGISTRY_INVALID_RANDOMIZER_ERROR` | `RandomizeError` | `TypeError` | `__setitem__`, `add`, `add_many` | The randomizer is not callable. |
| `RANDOMIZE_REGISTRY_KEY_NOT_FOUND_ERROR` | `RandomizeError` | `KeyError` | `__getitem__`, `__delitem__` | The key is in no tier. |
| `RANDOMIZE_REGISTRY_DELETE_GLOBAL_ERROR` | `RandomizeError` | `KeyError` | `__delitem__` | The key is a global override. |
| `RANDOMIZE_REGISTRY_DELETE_DEFAULT_ERROR` | `RandomizeError` | `KeyError` | `__delitem__` | The key is a built-in default. |
| `RANDOMIZE_REGISTRY_POP_NOT_FOUND_ERROR` | `RandomizeError` | `KeyError` | `pop` | The key is not a local override and no default was given. |

`randomize`, `bulk_randomizer` and the other [shared methods](#shared-with-randomizersregistry)
raise what is described on the page of `RandomizersRegistry`.

[⬅️ Back to main README](../../README.md#-registry--registries-and-scoping)
