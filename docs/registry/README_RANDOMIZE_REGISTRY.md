# 🗂️ `randomize/registry` — Registries and scoping

The folder that decides **which function generates the value for a type**. A registry maps a type to
a randomizer; the library ships one with the built-in defaults, you can add your own for the whole
program, and you can add them for one block of code only.

```python
from simplibs.randomize import RANDOMIZERS, LocalRegistry, add_randomizer
```

| You want … | Read |
|---|---|
| a randomizer of your own for the whole program | [`RandomizersRegistry`](README_RANDOMIZE_RANDOMIZERS_REGISTRY.md) (`RANDOMIZERS` is one) |
| a randomizer that lasts only for a block | [`LocalRegistry`](README_RANDOMIZE_LOCAL_REGISTRY.md) |
| to write or annotate a registry | [`RegistryBase`](README_RANDOMIZE_REGISTRY_BASE.md) |
| to know which registry is active | [`state`](README_RANDOMIZE_STATE.md) |

---

## A note on the lookup order

A lookup asks the registry that is active, and that registry asks its tiers in order: a
[`LocalRegistry`](README_RANDOMIZE_LOCAL_REGISTRY.md) its local overrides, then the global
overrides, then the defaults; `RANDOMIZERS` its overrides, then the defaults. The first match wins,
so what you register always beats a default.

## A note on the class hierarchy

```
RegistryBase[K, V]                 a MutableMapping, the read-only defaults, the `with` block
├── RandomizersRegistry[K, V]      two tiers: overrides, defaults        (RANDOMIZERS is one)
└── LocalRegistry[K, V]            three tiers: local, global, defaults
```

Both are assembled from small mixins (`MappingDunders`, `MappingMethods`, `SubclassMethods`,
`KeyCheckers`, `PublicHelpers` and `ContextualApi`), one concern per file.

---

## 🧭 Table of Contents

* [`RANDOMIZERS`](#randomizers)
* [`The module-level functions`](#the-module-level-functions)
* [Errors of this package](#errors-of-this-package)

[⬅️ Back to main README](../../README.md#-registry--registries-and-scoping)

---

### `RANDOMIZERS`

The global registry: one `RandomizersRegistry` created when the package is imported. Whatever you
register here is used by every `randomize()` call that is not inside a `LocalRegistry`.

**Type:** [`RandomizersRegistry`](README_RANDOMIZE_RANDOMIZERS_REGISTRY.md).

**Example usage:**
```python
RANDOMIZERS[bytearray] = lambda **kwargs: bytearray(b"hello")
randomize(bytearray)                            # -> bytearray(b'hello')
randomize(list[bytearray], min_length=1, max_length=1)    # -> [bytearray(b'hello')]
RANDOMIZERS.remove(bytearray)()                 # -> bytearray(b'hello')
```

**Under the hood:**
```python
RANDOMIZERS = RandomizersRegistry()
```

> 💡 A registration is global and lasts until the program ends or it is removed. For a change that
> must not outlive a block (a test, one request), use a
> [`LocalRegistry`](README_RANDOMIZE_LOCAL_REGISTRY.md) instead.

[▲ Back to top](#-table-of-contents)

---

### `The module-level functions`

Six functions that are the methods of `RANDOMIZERS` under shorter names, so a registration is one
import and one call.

| Function | The same as | Card |
|---|---|---|
| `add_randomizer(key, randomizer)` | `RANDOMIZERS.add(key, randomizer)` | [`add`](README_RANDOMIZE_RANDOMIZERS_REGISTRY.md#add) |
| `add_randomizers(mapping)` | `RANDOMIZERS.add_many(mapping)` | [`add_many`](README_RANDOMIZE_RANDOMIZERS_REGISTRY.md#add_many) |
| `remove_randomizer(key)` | `RANDOMIZERS.remove(key)` | [`remove`](README_RANDOMIZE_RANDOMIZERS_REGISTRY.md#remove) |
| `remove_randomizers(keys)` | `RANDOMIZERS.remove_many(keys)` | [`remove_many`](README_RANDOMIZE_RANDOMIZERS_REGISTRY.md#remove_many) |
| `reset_randomizers()` | `RANDOMIZERS.reset()` | [`reset`](README_RANDOMIZE_RANDOMIZERS_REGISTRY.md#reset) |
| `subclass_search(value_type)` | `RANDOMIZERS.subclass_search(value_type)` | [`subclass_search`](README_RANDOMIZE_RANDOMIZERS_REGISTRY.md#subclass_search) |

**Raises:** what the method raises; see its card.

**Example usage:**
```python
add_randomizer(bytearray, lambda **kwargs: bytearray(b"a"))
add_randomizers({memoryview: lambda **kwargs: memoryview(b"m")})
randomize(bytearray)                            # -> bytearray(b'a')
remove_randomizers([bytearray, memoryview])
reset_randomizers()
bytearray in RANDOMIZERS                        # -> False
```

**Under the hood:**
```python
add_randomizer = RANDOMIZERS.add
add_randomizers = RANDOMIZERS.add_many
remove_randomizer = RANDOMIZERS.remove
remove_randomizers = RANDOMIZERS.remove_many
reset_randomizers = RANDOMIZERS.reset
subclass_search = RANDOMIZERS.subclass_search
```

> 💡 They are *bound methods* of the global registry: `add_randomizer` always writes to
> `RANDOMIZERS`, never to the active `LocalRegistry`. Inside a `with` block write to the local
> registry itself.

[▲ Back to top](#-table-of-contents)

---

### Errors of this package

| Error name | Card | Wraps | Raised by | When |
|---|---|---|---|---|
| `RANDOMIZE_REGISTRY_INVALID_KEY_ERROR` | `RandomizeError` | `ValueError` | [`__setitem__`, `add`](README_RANDOMIZE_RANDOMIZERS_REGISTRY.md#__setitem__) | The key is `None`. |
| `RANDOMIZE_REGISTRY_INVALID_RANDOMIZER_ERROR` | `RandomizeError` | `TypeError` | [`__setitem__`, `add`](README_RANDOMIZE_RANDOMIZERS_REGISTRY.md#__setitem__) | The randomizer is not callable. |
| `RANDOMIZE_REGISTRY_KEY_NOT_FOUND_ERROR` | `RandomizeError` | `KeyError` | [`__getitem__`, `__delitem__`](README_RANDOMIZE_RANDOMIZERS_REGISTRY.md#__getitem__) | The key is in no tier. |
| `RANDOMIZE_REGISTRY_DELETE_DEFAULT_ERROR` | `RandomizeError` | `KeyError` | [`__delitem__`](README_RANDOMIZE_RANDOMIZERS_REGISTRY.md#__delitem__) | The key is a built-in default. |
| `RANDOMIZE_REGISTRY_DELETE_GLOBAL_ERROR` | `RandomizeError` | `KeyError` | [`__delitem__` of a `LocalRegistry`](README_RANDOMIZE_LOCAL_REGISTRY.md#__delitem__) | The key is a global override. |
| `RANDOMIZE_REGISTRY_POP_NOT_FOUND_ERROR` | `RandomizeError` | `KeyError` | [`pop`](README_RANDOMIZE_RANDOMIZERS_REGISTRY.md#pop) | The key is not an override and no default was given. |

[⬅️ Back to main README](../../README.md#-registry--registries-and-scoping)
