# 🔖 `randomize/ALL_DEFAULT` — The built-in randomizers

The mappings that hold every randomizer the library ships with. A registry reads them last: a
randomizer you register for a type wins, and what you did not register is found here.

```python
from simplibs.randomize import ALL_DEFAULT
```

`ALL_DEFAULT` is the union of the groups below, and each group is a mapping of its own that can be
imported just as well (`ALL_PRIMITIVES`, `ALL_COLLECTIONS`, …).

---

## A note on `MappingProxyType`

Every mapping is a `MappingProxyType`, a **read-only view**. The built-in defaults cannot be changed
by accident, and one reference can be shared by every registry. To change what a type gives,
register your own randomizer
([`RANDOMIZERS`](../registry/README_RANDOMIZE_RANDOMIZERS_REGISTRY.md)); the defaults stay as they
are.

```python
ALL_DEFAULT[int] = None      # -> raises: the mapping is read-only
```

## A note on the aliases

`ALL_COLLECTIONS` lists `typing.List` beside `list`, and `ALL_STRUCTURAL` lists `Union` beside
`UnionType` and `Enum` beside `EnumType`. Python writes one idea in more than one way, and the
lookup is by the exact key, so each way gets a row. `ALL_STRUCTURAL` keeps these names because the
class of `A | B` and the class of `Union[A, B]` are different objects, and so are `Enum` and its
metaclass `EnumType`.

---

## 🧭 Table of Contents

* [`ALL_DEFAULT`](#all_default)
* [`ALL_META_TYPES`](#all_meta_types)
* [`ALL_PRIMITIVES`](#all_primitives)
* [`ALL_SPECIAL`](#all_special)
* [`ALL_TEMPORAL`](#all_temporal)
* [`ALL_COLLECTIONS`](#all_collections)
* [`ALL_STRUCTURAL`](#all_structural)
* [Quick reference — all 27](#quick-reference--all-27)
* [Errors of this package](#errors-of-this-package)

[⬅️ Back to main README](../../README.md#-all_default--the-built-in-randomizers)

---

### `ALL_DEFAULT`

The union of all the groups: **27** keys.

**Type:** `MappingProxyType[Any, Callable[..., Any]]`

**Example usage:**
```python
from simplibs.randomize import ALL_DEFAULT, randomize_int

ALL_DEFAULT[int] is randomize_int          # -> True
len(ALL_DEFAULT)                           # -> 27
```

**Under the hood:**
```python
ALL_DEFAULT = MappingProxyType({
    **ALL_META_TYPES,
    **ALL_STAND_ALONE,
    **ALL_TYPE_AWARE,
})
```

[▲ Back to top](#-table-of-contents)

---

### `ALL_META_TYPES`

Python's own meta-types. **2** keys.

| Key | Randomizer |
|---|---|
| `typing.Any` | [`randomize_any`](README_RANDOMIZE_META_TYPES.md#randomize_any) |
| `NoneType` | [`get_none`](README_RANDOMIZE_META_TYPES.md#get_none) |

[▲ Back to top](#-table-of-contents)

---

### `ALL_PRIMITIVES`

The built-in basic types and `Decimal`. **6** keys.

| Key | Randomizer |
|---|---|
| `bool` | [`randomize_bool`](README_RANDOMIZE_PRIMITIVES.md#randomize_bool) |
| `int` | [`randomize_int`](README_RANDOMIZE_PRIMITIVES.md#randomize_int) |
| `float` | [`randomize_float`](README_RANDOMIZE_PRIMITIVES.md#randomize_float) |
| `str` | [`randomize_str`](README_RANDOMIZE_PRIMITIVES.md#randomize_str) |
| `bytes` | [`randomize_bytes`](README_RANDOMIZE_PRIMITIVES.md#randomize_bytes) |
| `decimal.Decimal` | [`randomize_decimal`](README_RANDOMIZE_PRIMITIVES.md#randomize_decimal) |

[▲ Back to top](#-table-of-contents)

---

### `ALL_SPECIAL`

Paths and UUIDs. **2** keys.

| Key | Randomizer |
|---|---|
| `pathlib.Path` | [`randomize_path`](README_RANDOMIZE_SPECIAL.md#randomize_path) |
| `uuid.UUID` | [`randomize_uuid`](README_RANDOMIZE_SPECIAL.md#randomize_uuid) |

[▲ Back to top](#-table-of-contents)

---

### `ALL_TEMPORAL`

Dates, times and durations. **4** keys.

| Key | Randomizer |
|---|---|
| `datetime.date` | [`randomize_date`](README_RANDOMIZE_TEMPORAL.md#randomize_date) |
| `datetime.datetime` | [`randomize_datetime`](README_RANDOMIZE_TEMPORAL.md#randomize_datetime) |
| `datetime.time` | [`randomize_time`](README_RANDOMIZE_TEMPORAL.md#randomize_time) |
| `datetime.timedelta` | [`randomize_timedelta`](README_RANDOMIZE_TEMPORAL.md#randomize_timedelta) |

[▲ Back to top](#-table-of-contents)

---

### `ALL_COLLECTIONS`

The generic collections, and the `typing` aliases that spell the same. **8** keys.

| Key | Randomizer |
|---|---|
| `dict` | [`randomize_dict`](README_RANDOMIZE_COLLECTIONS.md#randomize_dict) |
| `list` | [`randomize_list`](README_RANDOMIZE_COLLECTIONS.md#randomize_list) |
| `set` | [`randomize_set`](README_RANDOMIZE_COLLECTIONS.md#randomize_set) |
| `tuple` | [`randomize_tuple`](README_RANDOMIZE_COLLECTIONS.md#randomize_tuple) |
| `typing.Dict` | [`randomize_dict`](README_RANDOMIZE_COLLECTIONS.md#randomize_dict) |
| `typing.List` | [`randomize_list`](README_RANDOMIZE_COLLECTIONS.md#randomize_list) |
| `typing.Set` | [`randomize_set`](README_RANDOMIZE_COLLECTIONS.md#randomize_set) |
| `typing.Tuple` | [`randomize_tuple`](README_RANDOMIZE_COLLECTIONS.md#randomize_tuple) |

[▲ Back to top](#-table-of-contents)

---

### `ALL_STRUCTURAL`

Choices: `Literal`, `Union` and `Enum`, each under every name Python gives it. **5** keys.

| Key | Randomizer |
|---|---|
| `typing.Literal` | [`randomize_literal`](README_RANDOMIZE_STRUCTURAL.md#randomize_literal) |
| `types.UnionType` | [`randomize_union`](README_RANDOMIZE_STRUCTURAL.md#randomize_union) |
| `typing.Union` | [`randomize_union`](README_RANDOMIZE_STRUCTURAL.md#randomize_union) |
| `enum.Enum` | [`randomize_enum`](README_RANDOMIZE_STRUCTURAL.md#randomize_enum) |
| `enum.EnumType` | [`randomize_enum`](README_RANDOMIZE_STRUCTURAL.md#randomize_enum) |

[▲ Back to top](#-table-of-contents)

---

### Quick reference — all 27

| Group | Keys |
|---|---|
| `ALL_META_TYPES` | 2 |
| `ALL_PRIMITIVES` | 6 |
| `ALL_SPECIAL` | 2 |
| `ALL_TEMPORAL` | 4 |
| `ALL_COLLECTIONS` | 8 |
| `ALL_STRUCTURAL` | 5 |
| **together** (`ALL_DEFAULT`) | **27** |

`ALL_STAND_ALONE` is `ALL_PRIMITIVES`, `ALL_SPECIAL` and `ALL_TEMPORAL` together (12 keys), and
`ALL_TYPE_AWARE` is `ALL_COLLECTIONS` and `ALL_STRUCTURAL` together (13 keys).

[▲ Back to top](#-table-of-contents)

---

### Errors of this package

These mappings raise no errors of their own: assigning to one raises the `TypeError` of
`MappingProxyType`.

[⬅️ Back to main README](../../README.md#-all_default--the-built-in-randomizers)
