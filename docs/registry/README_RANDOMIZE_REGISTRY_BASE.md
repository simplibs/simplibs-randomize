# 🗂️ `randomize/registry` — `RegistryBase`

The base class of both registries. It holds what they share: the read-only defaults, the contract of
the subclass search, and the `with` block that makes a registry the active one. You use it to write
a registry of your own or to annotate one; you do not create it.

```python
from simplibs.randomize import RegistryBase
```

| You want … | Use |
|---|---|
| to annotate "any registry" | `RegistryBase` |
| a registry to use | [`RandomizersRegistry`](README_RANDOMIZE_RANDOMIZERS_REGISTRY.md) or [`LocalRegistry`](README_RANDOMIZE_LOCAL_REGISTRY.md) |

---

## A note on the abstract part

`has_subclasses` and `subclass_search` are abstract. The two registries differ in where they look
for a base class (one tier, or two), so each supplies its own. A class that does not supply them
cannot be created.

## A note on the `with` block

Entering a registry stores two restore points in a frame that lives in a `ContextVar` of the
**instance**. The same instance can therefore be entered again inside its own block, or by another
thread or asyncio task at the same time, and each exit restores exactly what its own entry replaced.

---

## 🧭 Table of Contents

* [`RegistryBase`](#registrybase)
* [`_default_randomizers`](#_default_randomizers)
* [`has_subclasses`](#has_subclasses)
* [`subclass_search`](#subclass_search)
* [`__enter__`](#__enter__)
* [`__exit__`](#__exit__)
* [Errors of this package](#errors-of-this-package)

[⬅️ Back to main README](../../README.md#-registry--registries-and-scoping)

---

### `RegistryBase`

The abstract base of the registries: a `MutableMapping` with read-only defaults and a context
manager.

**Parameters:** none.

**Returns:**
* `RegistryBase`: Cannot be created itself; a subclass has to supply `has_subclasses` and
  `subclass_search`.

**Raises:**
* `TypeError`: `RegistryBase()` itself is created, or a subclass leaves an abstract method out. This
  is the plain `TypeError` of Python's `abc`, not a `RandomizeError`.

**Example usage:**
```python
isinstance(LocalRegistry(), RegistryBase)       # -> True
isinstance(RANDOMIZERS, RegistryBase)           # -> True
RegistryBase()                                  # -> raises: an abstract class cannot be created
```

**Under the hood:**
```python
class RegistryBase(MutableMapping[K, V]):

    def __init__(self) -> None:
        self.__default_randomizers = ALL_DEFAULT
        self._context_frames: ContextVar[list] = ContextVar("simplibs_randomize_registry_frame")
```

[▲ Back to top](#-table-of-contents)

---

### `_default_randomizers`

The built-in defaults, as a read-only mapping; the same object for every registry.

**Returns:**
* `Mapping`: The mapping of all default randomizers.

**Raises:** nothing of its own.

**Example usage:**
```python
from simplibs.randomize import ALL_DEFAULT

registry = LocalRegistry()
registry._default_randomizers is ALL_DEFAULT        # -> True
registry._default_randomizers[int] = None           # -> raises: the mapping is read-only
```

**Under the hood:**
```python
@property
def _default_randomizers(self) -> Mapping:
    return self.__default_randomizers
```

> 💡 A property, with a leading underscore: it is for the registries and for tests, not for everyday
> use.

[▲ Back to top](#-table-of-contents)

---

### `has_subclasses`

Abstract: whether any class is registered for the subclass search.

**Returns:**
* `bool`: `True` when some class is registered.

**Raises:** nothing of its own.

**Example usage:**
```python
LocalRegistry().has_subclasses()                    # -> False
```

**Under the hood:**
```python
@abstractmethod
def has_subclasses(self) -> bool:
    ...
```

[▲ Back to top](#-table-of-contents)

---

### `subclass_search`

Abstract: finds the randomizer of a registered base class of `value_type`.

**Parameters:**
* `value_type` (*Any*): The class whose base classes are looked up.

**Returns:**
* `V | None`: The randomizer, or `None`.

**Raises:** nothing of its own.

**Example usage:**
```python
LocalRegistry().subclass_search(int)                # -> None
```

**Under the hood:**
```python
@abstractmethod
def subclass_search(self, value_type: Any) -> V | None:
    ...
```

[▲ Back to top](#-table-of-contents)

---

### `__enter__`

Makes this registry the active one in the current thread or task; `with registry:` calls it.

**Returns:**
* `RegistryBase`: The registry itself, so `with LocalRegistry() as registry:` works.

**Raises:** nothing of its own.

**Example usage:**
```python
from simplibs.randomize.registry.state import get_current_registry

registry = LocalRegistry()
get_current_registry() is registry                  # -> False
with registry as active:
    active is registry                              # -> True
    get_current_registry() is registry              # -> True
```

**Why a frame.** `CURRENT_REGISTRY.set` gives a restore point, and the frame keeps it together with
the restore point of the instance's own variable. A plain list on the instance would be shared by
every thread that enters it; the frame lives in a `ContextVar`, so each thread and task has its own.

**Under the hood:**
```python
def __enter__(self) -> "RegistryBase":
    from ..state import CURRENT_REGISTRY
    frame = [CURRENT_REGISTRY.set(self), None]
    frame[1] = self._context_frames.set(frame)
    return self
```

[▲ Back to top](#-table-of-contents)

---

### `__exit__`

Restores the registry that was active before the matching `__enter__`; `with` calls it, also when
the block raised.

**Parameters:**
* `*exc_info` (*Any*): The exception details of the block; they are ignored, and an exception from
  the block is not suppressed.

**Returns:**
* `None`: Nothing; an exception of the block goes on.

**Raises:** nothing of its own.

**Example usage:**
```python
from simplibs.randomize.registry.state import get_current_registry

registry = LocalRegistry()
with registry:
    with registry:
        pass
    get_current_registry() is registry              # -> True
get_current_registry() is RANDOMIZERS               # -> True
```

**Under the hood:**
```python
def __exit__(self, *exc_info) -> None:
    from ..state import CURRENT_REGISTRY
    frame = self._context_frames.get()
    CURRENT_REGISTRY.reset(frame[0])
    self._context_frames.reset(frame[1])
```

[▲ Back to top](#-table-of-contents)

---

### Errors of this package

It raises no cards of its own: the only error is the `TypeError` of Python for an abstract class.

[⬅️ Back to main README](../../README.md#-registry--registries-and-scoping)
