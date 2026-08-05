# 🎲 Standalone & Type-Aware Randomizers Reference

Tento dokument obsahuje detailní přehled všech vestavěných generátorů náhodných hodnot (randomizérů) dostupných v balíčku `simplibs.randomize`. Všechny níže uvedené funkce lze importovat přímo z hlavního balíčku:

```python
from simplibs.randomize import randomize_int, randomize_str, randomize_list ...

```

---

## 🧭 Obsah (Table of Contents)

* [1. Standalone Randomizers](https://www.google.com/search?q=%231-standalone-randomizers)
* [Primitives (Základní typy)](https://www.google.com/search?q=%23primitives-z%C3%A1kladn%C3%AD-typy)
* [`randomize_bool`](https://www.google.com/search?q=%23randomize_bool)
* [`randomize_bytes`](https://www.google.com/search?q=%23randomize_bytes)
* [`randomize_decimal`](https://www.google.com/search?q=%23randomize_decimal)
* [`randomize_float`](https://www.google.com/search?q=%23randomize_float)
* [`randomize_int`](https://www.google.com/search?q=%23randomize_int)
* [`randomize_str`](https://www.google.com/search?q=%23randomize_str)


* [Special (Speciální typy)](https://www.google.com/search?q=%23special-speci%C3%A1ln%C3%AD-typy)
* [`randomize_path`](https://www.google.com/search?q=%23randomize_path)
* [`randomize_uuid`](https://www.google.com/search?q=%23randomize_uuid)


* [Temporal (Časové a datumové typy)](https://www.google.com/search?q=%23temporal-%C4%8Dasov%C3%A9-a-datumov%C3%A9-typy)
* [`randomize_date`](https://www.google.com/search?q=%23randomize_date)
* [`randomize_datetime`](https://www.google.com/search?q=%23randomize_datetime)
* [`randomize_time`](https://www.google.com/search?q=%23randomize_time)
* [`randomize_timedelta`](https://www.google.com/search?q=%23randomize_timedelta)




* [2. Type-Aware Randomizers](https://www.google.com/search?q=%232-type-aware-randomizers)
* [Collections (Kolekce)](https://www.google.com/search?q=%23collections-kolekce)
* [`randomize_dict`](https://www.google.com/search?q=%23randomize_dict)
* [`randomize_list`](https://www.google.com/search?q=%23randomize_list)
* [`randomize_set`](https://www.google.com/search?q=%23randomize_set)
* [`randomize_tuple`](https://www.google.com/search?q=%23randomize_tuple)


* [Structural (Strukturální typové nápovědy)](https://www.google.com/search?q=%23structural-struktur%C3%A1ln%C3%AD-typov%C3%A9-n%C3%A1pov%C4%9Bdy)
* [`randomize_enum`](https://www.google.com/search?q=%23randomize_enum)
* [`randomize_literal`](https://www.google.com/search?q=%23randomize_literal)
* [`randomize_union`](https://www.google.com/search?q=%23randomize_union)




* [3. Meta Types](https://www.google.com/search?q=%233-meta-types)
* [`get_none`](https://www.google.com/search?q=%23get_none)
* [`randomize_any`](https://www.google.com/search?q=%23randomize_any)



---

## 1. Standalone Randomizers

Generátory pro samostatné datové typy, které nevyžadují dodatečnou strukturu typu (typové argumenty).

[▲ Zpět na obsah](https://www.google.com/search?q=%23-obsah-table-of-contents)

---

### Primitives (Základní typy)

#### `randomize_bool`

Generates a random boolean value.

* **Parameters:**
* `true_probability` (*float*, optional): Probability of returning `True` (0.0 to 1.0). Defaults to `0.5`.


* **Returns:**
* `bool`: Random `True` or `False`.



```python
from simplibs.randomize import randomize_bool

# Generate with 80% chance of True
is_active = randomize_bool(true_probability=0.8)

```

[▲ Zpět na obsah](https://www.google.com/search?q=%23-obsah-table-of-contents)

---

#### `randomize_bytes`

Generates a random sequence of bytes.

* **Parameters:**
* `min_length` (*int*, optional): Minimum length in bytes. Defaults to `5`.
* `max_length` (*int*, optional): Maximum length in bytes. Defaults to `15`.


* **Returns:**
* `bytes`: Random bytes object with a length between `min_length` and `max_length`.



```python
from simplibs.randomize import randomize_bytes

token = randomize_bytes(min_length=10, max_length=20)

```

[▲ Zpět na obsah](https://www.google.com/search?q=%23-obsah-table-of-contents)

---

#### `randomize_decimal`

Generates a random Decimal value.

* **Parameters:**
* `min_value` (*float*, optional): Lower bound of the generated value. Defaults to `0.0`.
* `max_value` (*float*, optional): Upper bound of the generated value. Defaults to `1000.0`.
* `exponent` (*int*, optional): Decimal precision exponent (e.g., -2 for hundredths). Must be non-positive. Defaults to `-2`.


* **Returns:**
* `Decimal`: Random Decimal value quantized to the specified exponent.



```python
from simplibs.randomize import randomize_decimal

price = randomize_decimal(min_value=1.99, max_value=99.99, exponent=-2)

```

[▲ Zpět na obsah](https://www.google.com/search?q=%23-obsah-table-of-contents)

---

#### `randomize_float`

Generates a random floating-point number within a specified range.

* **Parameters:**
* `min_value` (*float*, optional): Lower bound of the generated value. Defaults to `0.0`.
* `max_value` (*float*, optional): Upper bound of the generated value. Defaults to `1000.0`.
* `ndigits` (*int*, optional): Number of decimal places to round to. Defaults to `2`.


* **Returns:**
* `float`: Random float rounded to `ndigits` decimal places.



```python
from simplibs.randomize import randomize_float

temperature = randomize_float(min_value=-10.0, max_value=40.0, ndigits=1)

```

[▲ Zpět na obsah](https://www.google.com/search?q=%23-obsah-table-of-contents)

---

#### `randomize_int`

Generates a random integer within a specified range.

* **Parameters:**
* `min_value` (*int*, optional): Lower bound (inclusive). Defaults to `0`.
* `max_value` (*int*, optional): Upper bound (inclusive). Defaults to `1000`.


* **Returns:**
* `int`: Random integer from the interval [`min_value`, `max_value`].



```python
from simplibs.randomize import randomize_int

age = randomize_int(min_value=18, max_value=65)

```

[▲ Zpět na obsah](https://www.google.com/search?q=%23-obsah-table-of-contents)

---

#### `randomize_str`

Generates a random text string.

* **Parameters:**
* `min_length` (*int*, optional): Minimum string length. Defaults to `5`.
* `max_length` (*int*, optional): Maximum string length. Defaults to `15`.
* `alphabet` (*str*, optional): Set of characters used to build the string. Defaults to `ascii_letters + digits`.


* **Returns:**
* `str`: Random string with length between `min_length` and `max_length`.



```python
from simplibs.randomize import randomize_str

username = randomize_str(min_length=8, max_length=12, alphabet="abcdefghijklmnopqrstuvwxyz")

```

[▲ Zpět na obsah](https://www.google.com/search?q=%23-obsah-table-of-contents)

---

### Special (Speciální typy)

#### `randomize_path`

Generates a random file path (the file does not need to exist).

* **Parameters:**
* `directory` (*str | Path*, optional): Directory where the path should reside. Defaults to `"/tmp"`.
* `extension` (*str*, optional): File extension (including leading dot). Defaults to `".txt"`.
* `name_length` (*int*, optional): Length of the randomly generated base filename. Defaults to `10`.


* **Returns:**
* `Path`: Path object composed of `directory / random_name + extension`.



```python
from simplibs.randomize import randomize_path

file_path = randomize_path(directory="/var/log", extension=".csv", name_length=8)

```

[▲ Zpět na obsah](https://www.google.com/search?q=%23-obsah-table-of-contents)

---

#### `randomize_uuid`

Generates a random UUID.

* **Parameters:**
* `version` (*int*, optional): UUID version specification (currently supports version 4 - random). Defaults to `4`.


* **Returns:**
* `uuid.UUID`: Random UUID object.



```python
from simplibs.randomize import randomize_uuid

unique_id = randomize_uuid()

```

[▲ Zpět na obsah](https://www.google.com/search?q=%23-obsah-table-of-contents)

---

### Temporal (Časové a datumové typy)

#### `randomize_date`

Generates a random calendar date within a specified range.

* **Parameters:**
* `start` (*date*, optional): Earliest allowable date (inclusive). Defaults to `date(2020, 1, 1)`.
* `end` (*date*, optional): Latest allowable date (inclusive). Defaults to `date(2025, 12, 31)`.


* **Returns:**
* `date`: Random date object from the interval [`start`, `end`].



```python
from datetime import date
from simplibs.randomize import randomize_date

event_date = randomize_date(start=date(2026, 1, 1), end=date(2026, 12, 31))

```

[▲ Zpět na obsah](https://www.google.com/search?q=%23-obsah-table-of-contents)

---

#### `randomize_datetime`

Generates a random datetime within a specified range.

* **Parameters:**
* `start` (*datetime*, optional): Earliest allowable timestamp (inclusive). Defaults to `datetime(2020, 1, 1)`.
* `end` (*datetime*, optional): Latest allowable timestamp (inclusive). Defaults to `datetime(2025, 12, 31)`.


* **Returns:**
* `datetime`: Random datetime object from the interval [`start`, `end`].



```python
from datetime import datetime
from simplibs.randomize import randomize_datetime

created_at = randomize_datetime(start=datetime(2026, 1, 1), end=datetime(2026, 6, 30))

```

[▲ Zpět na obsah](https://www.google.com/search?q=%23-obsah-table-of-contents)

---

#### `randomize_time`

Generates a random time of day (independent of date).

* **Parameters:**
* `min_hour` (*int*, optional): Minimum allowable hour (0 to 23). Defaults to `0`.
* `max_hour` (*int*, optional): Maximum allowable hour (0 to 23). Defaults to `23`.


* **Returns:**
* `time`: Random time object with hours, minutes, and seconds.



```python
from simplibs.randomize import randomize_time

work_start = randomize_time(min_hour=6, max_hour=9)

```

[▲ Zpět na obsah](https://www.google.com/search?q=%23-obsah-table-of-contents)

---

#### `randomize_timedelta`

Generates a random time duration/interval.

* **Parameters:**
* `min_seconds` (*int*, optional): Minimum duration in seconds. Defaults to `0`.
* `max_seconds` (*int*, optional): Maximum duration in seconds. Defaults to `2592000` (30 days).


* **Returns:**
* `timedelta`: Random timedelta instance between `min_seconds` and `max_seconds`.



```python
from simplibs.randomize import randomize_timedelta

delay = randomize_timedelta(min_seconds=60, max_seconds=3600)

```

[▲ Zpět na obsah](https://www.google.com/search?q=%23-obsah-table-of-contents)

---

## 2. Type-Aware Randomizers

Generátory, které analyzují a zpracovávají vnitřní strukturu generických typů (např. `list[int]`, `Union[str, int]`).

[▲ Zpět na obsah](https://www.google.com/search?q=%23-obsah-table-of-contents)

---

### Collections (Kolekce)

#### `randomize_dict`

Generates a random dictionary based on a parameterized dictionary type hint.

* **Parameters:**
* `dict_type` (*Any*, optional): Parameterized dict type hint (e.g., `dict[str, int]` or `dict[int, float]`). If bare `dict` is passed, defaults to `dict[str, str]`. Defaults to `dict`.
* `min_length` (*int*, optional): Minimum allowable number of key-value pairs in the generated dictionary. Defaults to `1`.
* `max_length` (*int*, optional): Maximum allowable number of key-value pairs in the generated dictionary. Defaults to `5`.


* **Returns:**
* `dict[Any, Any]`: Dictionary populated with randomly generated key-value pairs matching specified types.



```python
from simplibs.randomize import randomize_dict

mapping = randomize_dict(dict_type=dict[str, int], min_length=2, max_length=4)

```

[▲ Zpět na obsah](https://www.google.com/search?q=%23-obsah-table-of-contents)

---

#### `randomize_list`

Generates a random list based on a parameterized list type hint.

* **Parameters:**
* `list_type` (*Any*, optional): Parameterized list type hint (e.g., `list[int]` or `list[str]`). If bare `list` is passed, defaults to `list[str]`. Defaults to `list`.
* `min_length` (*int*, optional): Minimum allowable number of items in the generated list. Defaults to `1`.
* `max_length` (*int*, optional): Maximum allowable number of items in the generated list. Defaults to `5`.


* **Returns:**
* `list[Any]`: List populated with randomly generated items matching the specified type.



```python
from simplibs.randomize import randomize_list

numbers = randomize_list(list_type=list[int], min_length=3, max_length=10)

```

[▲ Zpět na obsah](https://www.google.com/search?q=%23-obsah-table-of-contents)

---

#### `randomize_set`

Generates a random set based on a parameterized set type hint.

* **Parameters:**
* `set_type` (*Any*, optional): Parameterized set type hint (e.g., `set[int]` or `set[str]`). If bare `set` is passed, defaults to `set[str]`. Defaults to `set[str]`.
* `min_length` (*int*, optional): Minimum allowable number of unique items in the generated set. Defaults to `1`.
* `max_length` (*int*, optional): Maximum allowable number of unique items in the generated set. Defaults to `5`.
* `max_attempts` (*int*, optional): Maximum insertion attempts to fulfill target length when duplicate values are generated. Defaults to `50`.


* **Returns:**
* `set[Any]`: Set populated with randomly generated unique items matching the specified type.



```python
from simplibs.randomize import randomize_set

tags = randomize_set(set_type=set[str], min_length=2, max_length=5)

```

[▲ Zpět na obsah](https://www.google.com/search?q=%23-obsah-table-of-contents)

---

#### `randomize_tuple`

Generates a random tuple based on a parameterized tuple type hint.

* **Parameters:**
* `tuple_type` (*Any*, optional): Parameterized tuple type hint (e.g., `tuple[int, ...]` or `tuple[str, int]`). If bare `tuple` is passed, defaults to `tuple[str, ...]`. Defaults to `tuple`.
* `min_length` (*int*, optional): Minimum allowable number of items in the generated tuple. Defaults to `1`.
* `max_length` (*int*, optional): Maximum allowable number of items in the generated tuple. Defaults to `5`.


* **Returns:**
* `tuple[Any, ...]`: Tuple populated with randomly generated items matching the specified type.



```python
from simplibs.randomize import randomize_tuple

point = randomize_tuple(tuple_type=tuple[int, int, int])

```

[▲ Zpět na obsah](https://www.google.com/search?q=%23-obsah-table-of-contents)

---

### Structural (Strukturální typové nápovědy)

#### `randomize_enum`

Generates a random Enum member from a provided Enum class.

* **Parameters:**
* `enum_type` (*type[Enum]*, optional): Enum class from which a member is selected. Defaults to `Enum`.
* `exclude` (*Iterable[Enum] | None*, optional): Optional iterable of specific Enum members to exclude from selection. Defaults to `None`.


* **Returns:**
* `Enum | None`: Randomly selected Enum member, or `None` if an unparameterized base Enum is provided.



```python
from enum import Enum
from simplibs.randomize import randomize_enum

class Status(Enum):
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"

status = randomize_enum(enum_type=Status, exclude=[Status.REJECTED])

```

[▲ Zpět na obsah](https://www.google.com/search?q=%23-obsah-table-of-contents)

---

#### `randomize_literal`

Generates a random value based on a parameterized Literal type hint.

* **Parameters:**
* `literal_type` (*Any*, optional): Parameterized Literal type hint (e.g., `Literal["red", "green", "blue"]` or `Literal[1, 2, 3]`). Defaults to `Literal`.


* **Returns:**
* `Any`: Randomly selected literal value from the specified choices.



```python
from typing import Literal
from simplibs.randomize import randomize_literal

color = randomize_literal(literal_type=Literal["red", "green", "blue"])

```

[▲ Zpět na obsah](https://www.google.com/search?q=%23-obsah-table-of-contents)

---

#### `randomize_union`

Generates a random value based on a Union type hint (e.g., `Union[int, str]` or `int | str | None`).

* **Parameters:**
* `union_type` (*Any*, optional): Union type hint (`Union[...]` or `A | B` syntax). Defaults to `UnionType`.
* `none_probability` (*float*, optional): Probability of returning `None` when `None` / `type(None)` is included in the Union variants. Must be between 0.0 and 1.0. Defaults to `0.3`.


* **Returns:**
* `Any`: Randomly generated value matching one of the union variants, or `None`.



```python
from typing import Union
from simplibs.randomize import randomize_union

val = randomize_union(union_type=Union[int, str, None], none_probability=0.1)

```

[▲ Zpět na obsah](https://www.google.com/search?q=%23-obsah-table-of-contents)

---

## 3. Meta Types

Generátory pro speciální meta-typy systému Python a hodnoty `None`.

[▲ Zpět na obsah](https://www.google.com/search?q=%23-obsah-table-of-contents)

---

#### `get_none`

Returns None type.

* **Returns:**
* `None`: Always returns `None`.



```python
from simplibs.randomize import get_none

empty_value = get_none() # -> None

```

[▲ Zpět na obsah](https://www.google.com/search?q=%23-obsah-table-of-contents)

---

#### `randomize_any`

Generates a random value for the Any meta-type from candidate types or values.

If no choices are provided, defaults to generating a string value.

* **Parameters:**
* `*choices` (*Any*): Candidate data types or values to randomly choose from.
* `validate` (*bool*, optional): Whether to validate the presence of provided types within the global registry. Set to `False` when supplying local non-registered types or specific instances. Defaults to `True`.


* **Returns:**
* `Any`: Randomly generated value based on one of the selected choices.



```python
from simplibs.randomize import randomize_any

# Pick randomly from candidate types and generate a value
any_val = randomize_any(int, str, bool)

```

[▲ Zpět na obsah](https://www.google.com/search?q=%23-obsah-table-of-contents)

---
