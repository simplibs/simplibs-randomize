# 🗂️ `randomize/registry/state` — The active registry

The two objects that answer "which registry is active right now?". A function that generates a value
never receives a registry as an argument; it asks here.

```python
from simplibs.randomize.registry.state import CURRENT_REGISTRY, get_current_registry
```

| You want … | Use |
|---|---|
| the registry that a lookup would use now | `get_current_registry()` |
| to make a registry active for a block | `with registry:` ([`RegistryBase`](README_RANDOMIZE_REGISTRY_BASE.md#__enter__)) |

---

## A note on why a `ContextVar`

A plain module variable would be shared by every thread and every asyncio task, so a `with` block in
one of them would leak into the others. A `ContextVar` gives each thread and task its own value, and
`reset` restores exactly the value that the matching `set` replaced, which makes nested blocks
unwind correctly.

---

## 🧭 Table of Contents

* [`CURRENT_REGISTRY`](#current_registry)
* [`get_current_registry`](#get_current_registry)
* [Errors of this package](#errors-of-this-package)

[⬅️ Back to main README](../../README.md#-registry--registries-and-scoping)

---

### `CURRENT_REGISTRY`

Holds the registry that a `with` block has made active, or `None` when no block is open.

**Type:** `ContextVar[Optional[RegistryBase]]`, default `None`.

**Example usage:**
```python
from simplibs.randomize.registry.state import CURRENT_REGISTRY

CURRENT_REGISTRY.get()                          # -> None
with LocalRegistry() as registry:
    CURRENT_REGISTRY.get() is registry          # -> True
CURRENT_REGISTRY.get()                          # -> None
```

**Under the hood:**
```python
CURRENT_REGISTRY: ContextVar[Optional["RegistryBase"]] = ContextVar(
    "current_registry", default=None
)
```

> 💡 Read it, do not set it. Activation belongs to `RegistryBase.__enter__` and `__exit__`, which
> also keep the restore point that makes nesting work.

[▲ Back to top](#-table-of-contents)

---

### `get_current_registry`

Returns the registry that a lookup uses now: the one a `with` block made active, or else the global
`RANDOMIZERS`.

**Parameters:** none.

**Returns:**
* `RegistryBase`: The active registry.

**Raises:** nothing of its own.

**Example usage:**
```python
from simplibs.randomize.registry.state import get_current_registry

get_current_registry() is RANDOMIZERS           # -> True
with LocalRegistry() as registry:
    get_current_registry() is registry          # -> True
get_current_registry() is RANDOMIZERS           # -> True
```

**Why it is the first call of a lookup.** `get_randomizer` asks it before anything else, so every
step of the lookup, and every nested lookup for `list[MyType]` or a `Union`, runs against the same
registry, with nothing passed along.

**Under the hood:**
```python
def get_current_registry() -> "RegistryBase":
    local_registry = CURRENT_REGISTRY.get()

    return (
        RANDOMIZERS
        if local_registry is None
        else local_registry
    )
```

[▲ Back to top](#-table-of-contents)

---

### Errors of this package

It raises no cards of its own.

[⬅️ Back to main README](../../README.md#-registry--registries-and-scoping)
