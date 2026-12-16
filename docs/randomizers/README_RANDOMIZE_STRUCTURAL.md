# 🔀 `randomize/structural` — Enum, Literal and Union

Three functions for types that describe a choice: an `Enum`, a `Literal` and a `Union` (also written
`A | B` and `Optional[T]`).

```python
from simplibs.randomize import randomize_enum, randomize_literal, randomize_union
```

| You want … | Use |
|---|---|
| a member of an `Enum` | `randomize_enum` |
| one of a few fixed values | `randomize_literal` |
| a value of one of several types, perhaps `None` | `randomize_union` |

---

## A note on the type that is required

The type parameter of all three functions is required, and a bare `Enum`, `Literal` or `Union` is an
error. They define no members, values or variants, so there is nothing to choose. The error says so,
instead of returning `None`.

---

## 🧭 Table of Contents

* [`randomize_enum`](#randomize_enum)
* [`randomize_literal`](#randomize_literal)
* [`randomize_union`](#randomize_union)
* [Errors of this package](#errors-of-this-package)

[⬅️ Back to main README](../../README.md#-structural--enum-literal-and-union)

---

### `randomize_enum`

Picks a random member of an `Enum`, optionally leaving some members out.

**Parameters:**
* `enum_type` (*type[Enum]*): Enum class from which a member is selected. The base class Enum itself
  has no members and is rejected.
* `exclude` (*Iterable[Enum] | None*, keyword-only, default `None`): Optional iterable of specific
  Enum members to exclude from selection.

**Returns:**
* `Enum`: Randomly selected Enum member.

**Raises:**
* `RandomizeError` (`RANDOMIZE_PARAM_TYPE_ERROR`): `enum_type` is not a class, or `exclude` is not
  an iterable (or `None`).
* `RandomizeError` (`RANDOMIZE_TYPE_ORIGIN_ERROR`): `enum_type` is a class but not an `Enum`.
* `RandomizeError` (`RANDOMIZE_ENUM_EMPTY_ERROR`): The enum has no members (the bare `Enum` is one).
* `RandomizeError` (`RANDOMIZE_ENUM_INVALID_MEMBER_ERROR`): `exclude` holds something that is not a
  member of `enum_type`.
* `RandomizeError` (`RANDOMIZE_ENUM_NO_MEMBERS_LEFT_ERROR`): `exclude` leaves no member to choose
  from.

**Example usage:**
```python
from enum import Enum

class Color(Enum):
    RED = 1
    GREEN = 2
    BLUE = 3

randomize_enum(Color, exclude=[Color.RED, Color.GREEN])      # -> <Color.BLUE: 3>
randomize_enum(Color, exclude=iter([Color.RED, Color.BLUE])) # -> <Color.GREEN: 2>
randomize_enum(Color, exclude=list(Color))                   # -> raises: every member is excluded
randomize_enum(Enum)                                         # -> raises: the bare Enum has no members
```

**Why the type is required.** `randomize_enum()` without an enum has nothing to pick from. It is an
error, not a `None`: a quiet `None` would travel on and fail much later, far from the cause.

**What `exclude` may be.** Any iterable of members: a list, a tuple, a set, even a generator.

<details>
<summary>🔍 Under the hood</summary>

```python
@value_type_name("enum_type")
def randomize_enum(
    enum_type: type[Enum],
    *,
    exclude: Iterable[Enum] | None = None,
) -> Enum:
    # 1. Snapshot of exclude (a one-shot iterator would be used up by the validations)
    if isinstance(exclude, Iterable):
        exclude = tuple(exclude)

    # 2. Validations
    if not (
        isinstance(enum_type, type)
        and issubclass(enum_type, Enum)
        and len(list(enum_type)) >= 1
        and (exclude is None or isinstance(exclude, Iterable))
        and (exclude is None or all(isinstance(item, enum_type) for item in exclude))
        and (exclude is None or len(list(enum_type)) > len(set(exclude)))
    ):
        validate_enum_type_is_class(enum_type)
        validate_enum_type_is_enum(enum_type)
        validate_enum_type_has_members(enum_type)
        validate_exclude_is_iterable_or_none(exclude)
        validate_exclude_members_belong_to_enum(enum_type, exclude)
        validate_exclude_not_all_members(enum_type, exclude)

    # 3. Exclusion
    excluded = set(exclude or ())

    # 4. Candidates
    candidates = [item for item in enum_type if item not in excluded]

    # 5. Selection
    return random.choice(candidates)
```

</details>

[▲ Back to top](#-table-of-contents)

---

### `randomize_literal`

Picks one random value of a `Literal` type.

**Parameters:**
* `literal_type` (*Any*): Parameterized Literal type hint (e.g., Literal["red", "green", "blue"] or
  Literal[1, 2, 3]). The bare Literal defines no values and is rejected.

**Returns:**
* `Any`: Randomly selected literal value from the specified choices.

**Raises:**
* `RandomizeError` (`RANDOMIZE_TYPE_ORIGIN_ERROR`): `literal_type` is not a `Literal`.
* `RandomizeError` (`RANDOMIZE_LITERAL_EMPTY_ERROR`): The `Literal` has no values (the bare
  `Literal`).

**Example usage:**
```python
from typing import Literal

randomize_literal(Literal["only"])                           # -> 'only'
randomize_literal(Literal["a", "b", 3, None])                # random: 'a', 'b', 3 or None
randomize_literal(Literal)                                   # -> raises: the bare Literal has no values
randomize_literal(str)                                       # -> raises: not a Literal
```

**Mixed values and nesting.** The values keep their types (`'a'`, `3`, `True`, `None`), and a nested
`Literal[Literal['a', 'b'], 'c']` is flattened, as Python does it.

<details>
<summary>🔍 Under the hood</summary>

```python
@value_type_name("literal_type")
def randomize_literal(
    literal_type: Any,
) -> Any:
    # 1. Validations
    if not (
        get_origin(literal_type) is Literal
        and len(get_args(literal_type)) >= 1
    ):
        validate_literal_type_is_literal(literal_type)
        validate_literal_type_has_values(literal_type)

    # 2. Allowed values
    allowed_values = get_args(literal_type)

    # 3. Selection
    return random.choice(allowed_values)
```

</details>

[▲ Back to top](#-table-of-contents)

---

### `randomize_union`

Picks one variant of a `Union` (or `A | B`) at random and generates a value of it; `None` has its
own probability.

**Parameters:**
* `union_type` (*Any*): Union type hint (Union[...] or A | B syntax). The bare Union and UnionType
  define no variants and are rejected.
* `none_probability` (*float | int*, keyword-only, default `0.3`): Probability of returning None
  when None / type(None) is included in the Union variants. Must be between 0 and 1 (0 never, 1
  always).

**Returns:**
* `Any`: Randomly generated value matching one of the union variants, or None.

**Raises:**
* `RandomizeError` (`RANDOMIZE_TYPE_ORIGIN_ERROR`): `union_type` is not a `Union`.
* `RandomizeError` (`RANDOMIZE_UNION_EMPTY_ERROR`): `union_type` is the bare `Union`, with no
  variants.
* `RandomizeError` (`RANDOMIZE_PARAM_TYPE_ERROR`): `none_probability` is not a `float` or an `int`
  (a `bool` is refused).
* `RandomizeError` (`RANDOMIZE_PARAM_BOUNDS_ERROR`): `none_probability` is outside `0` to `1`.
* `RandomizeError` (`RANDOMIZE_RESOLVE_NOT_FOUND_ERROR`): A variant has no randomizer; every variant
  is checked on every call, drawn or not.

**Example usage:**
```python
from typing import Optional, Union

randomize_union(Optional[int], none_probability=1)            # -> None
type(randomize_union(int | None, none_probability=0))         # -> <class 'int'>
type(randomize_union(Union[int, str]))                        # random: int or str
randomize_union(int)                                          # -> raises: not a Union
```

**How `None` is decided.** `none_probability` is tried first, and only when `None` is one of the
variants. Otherwise one of the other variants is chosen with equal probability. The variants keep
their arguments: `list[int] | None` gives lists of `int`.

**Why every variant is checked.** A variant without a randomizer would fail only when it happens to
be drawn. Checking all of them on every call makes the failure certain, so it is found the first
time.

<details>
<summary>🔍 Under the hood</summary>

```python
@value_type_name("union_type")
def randomize_union(
    union_type: Any,
    *,
    none_probability: float | int = 0.3,
) -> Any:
    from ....randomize import randomize

    # 1. Validations
    if not (
        get_origin(union_type) in (UnionType, Union)
        and len(get_args(union_type)) >= 1
        and type(none_probability) in (float, int)
        and 0.0 <= none_probability <= 1.0
    ):
        validate_union_type_is_union(union_type)
        validate_union_type_has_args(union_type)
        validate_none_probability_is_numeric(none_probability)
        validate_none_probability_in_range(none_probability)

    # 2. Type processing
    args = get_args(union_type)

    has_none = type(None) in args

    variants = [
        item_type
        for item_type in args
        if item_type is not type(None)
    ]

    # 3. Variant type check
    for variant in variants:
        validate_item_type_has_randomizer(variant)

    # 4. None selection
    if has_none and random.random() < none_probability:
        return None

    # 5. Variant selection
    variant = random.choice(variants)

    # 6. Calculation
    return randomize(variant)
```

</details>

[▲ Back to top](#-table-of-contents)

---

### Errors of this package

| Error name | Card | Wraps | Raised by | When |
|---|---|---|---|---|
| `RANDOMIZE_TYPE_ORIGIN_ERROR` | `RandomizeError` | `TypeError` | all three | The type is not an `Enum`, a `Literal` or a `Union`. |
| `RANDOMIZE_PARAM_TYPE_ERROR` | `RandomizeError` | `TypeError` | `randomize_enum`, `randomize_union` | `enum_type`, `exclude` or `none_probability` has the wrong type. |
| `RANDOMIZE_PARAM_BOUNDS_ERROR` | `RandomizeError` | `ValueError` | `randomize_union` | `none_probability` is outside `0` to `1`. |
| `RANDOMIZE_ENUM_EMPTY_ERROR` | `RandomizeError` | `ValueError` | `randomize_enum` | The enum has no members. |
| `RANDOMIZE_ENUM_INVALID_MEMBER_ERROR` | `RandomizeError` | `ValueError` | `randomize_enum` | `exclude` holds a non-member. |
| `RANDOMIZE_ENUM_NO_MEMBERS_LEFT_ERROR` | `RandomizeError` | `ValueError` | `randomize_enum` | `exclude` leaves nothing. |
| `RANDOMIZE_LITERAL_EMPTY_ERROR` | `RandomizeError` | `ValueError` | `randomize_literal` | The `Literal` has no values. |
| `RANDOMIZE_UNION_EMPTY_ERROR` | `RandomizeError` | `ValueError` | `randomize_union` | The `Union` has no variants. |
| `RANDOMIZE_RESOLVE_NOT_FOUND_ERROR` | `RandomizeError` | `KeyError` | `randomize_union` | A variant has no randomizer. |

[⬅️ Back to main README](../../README.md#-structural--enum-literal-and-union)
