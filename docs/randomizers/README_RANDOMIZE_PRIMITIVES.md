# 🔢 `randomize/primitives` — Basic values

Six functions that each generate one basic value: a `bool`, `bytes`, a `Decimal`, a `float`, an
`int` or a `str`. They are the leaves of the library: `randomize(int)`, `randomize(str)` and the
rest call them.

```python
from simplibs.randomize import randomize_bool, randomize_bytes, randomize_decimal, randomize_float, randomize_int, randomize_str
```

Every function takes **keyword-only** parameters and every parameter has a default, so each can be
called with nothing: `randomize_int()` gives an `int` from `0` to `1000`.

| You want … | Use |
|---|---|
| a flag, `True` or `False` | `randomize_bool` |
| a whole number | `randomize_int` |
| a number with decimal places as a `float` | `randomize_float` |
| a number with decimal places that is exact (money) | `randomize_decimal` |
| text | `randomize_str` |
| raw bytes | `randomize_bytes` |

---

## A note on the one `if` before the checks

Each function first tests all its parameters in **one** condition and runs the validators only when
that test fails. A valid call therefore pays for a single `if`; an invalid one gets the full,
precise error. That is why *Under the hood* shows the condition and the validators side by side.

## A note on exact types

A parameter that must be a number accepts exactly `int` or `float` (for `randomize_decimal` also
`Decimal`). A `bool` is **not** a number here: `True` would silently mean `1`.

## A note on the grid of `randomize_float` and `randomize_decimal`

Neither function rounds a random number. Each lists the values with the requested number of decimal
places that lie inside the range and picks one of them, every value equally likely. The result is
never outside the range. A range that contains no such value (`0.001` to `0.004` with two decimal
places) is an error, not a silent change of the range.

---

## 🧭 Table of Contents

* [`randomize_bool`](#randomize_bool)
* [`randomize_bytes`](#randomize_bytes)
* [`randomize_decimal`](#randomize_decimal)
* [`randomize_float`](#randomize_float)
* [`randomize_int`](#randomize_int)
* [`randomize_str`](#randomize_str)
* [Errors of this package](#errors-of-this-package)

[⬅️ Back to main README](../../README.md#-primitives--basic-values)

---

### `randomize_bool`

Generates a random `bool`; reach for it when you need a flag, optionally weighted towards `True`.

**Parameters:**
* `true_probability` (*float | int*, keyword-only, default `0.5`): Probability of returning True (0
  to 1, e.g. 0.25, or 0 and 1 for never and always).

**Returns:**
* `bool`: Random True or False.

**Raises:**
* `RandomizeError` (`RANDOMIZE_PARAM_TYPE_ERROR`): `true_probability` is not a `float` or an `int`
  (a `bool` is refused).
* `RandomizeError` (`RANDOMIZE_PARAM_BOUNDS_ERROR`): `true_probability` is outside `0` to `1`.

**Example usage:**
```python
randomize_bool(true_probability=1)       # -> True
randomize_bool(true_probability=0)       # -> False
randomize_bool(true_probability=0.8)     # random: True about 8 times in 10
randomize_bool(true_probability=1.5)     # -> raises: true_probability is outside 0 to 1
```

**Why a number and not a `bool`.** `True` is also the number `1`, so `true_probability=True` would
silently mean "always". A `bool` is refused, and `0` and `1` are the way to say "never" and
"always".

**Under the hood:**
```python
def randomize_bool(
    *,
    true_probability: float | int = 0.5
) -> bool:
    # 1. Validations
    if not (
        type(true_probability) in (float, int)
        and 0.0 <= true_probability <= 1.0
    ):
        validate_true_probability_is_numeric(true_probability)
        validate_true_probability_in_range(true_probability)

    # 2. Calculation
    return random.random() < true_probability
```

[▲ Back to top](#-table-of-contents)

---

### `randomize_bytes`

Generates a random `bytes` object whose length lies in a range.

**Parameters:**
* `min_length` (*int*, keyword-only, default `5`): Minimum length in bytes.
* `max_length` (*int*, keyword-only, default `15`): Maximum length in bytes.

**Returns:**
* `bytes`: Random bytes object with a length between min_length and max_length.

**Raises:**
* `RandomizeError` (`RANDOMIZE_PARAM_TYPE_ERROR`): `min_length` or `max_length` is not an `int` (a
  `bool` is refused).
* `RandomizeError` (`RANDOMIZE_PARAM_BOUNDS_ERROR`): `min_length` or `max_length` is negative.
* `RandomizeError` (`RANDOMIZE_PARAM_RANGE_ERROR`): `min_length` is greater than `max_length`.

**Example usage:**
```python
randomize_bytes(min_length=4, max_length=4)    # random: 4 random bytes
len(randomize_bytes())                          # random: 5 to 15
randomize_bytes(min_length=0, max_length=0)    # -> b''
randomize_bytes(min_length=9, max_length=3)    # -> raises: min_length is greater than max_length
```

<details>
<summary>🔍 Under the hood</summary>

```python
def randomize_bytes(
    *,
    min_length: int = 5,
    max_length: int = 15
) -> bytes:
    # 1. Validations
    if not (
        type(min_length) is int
        and type(max_length) is int
        and min_length >= 0
        and max_length >= 0
        and min_length <= max_length
    ):
        validate_min_length_is_int(min_length, "bytes")
        validate_max_length_is_int(max_length, "bytes")
        validate_min_length_is_non_negative(min_length, "bytes")
        validate_max_length_is_non_negative(max_length, "bytes")
        validate_min_length_le_max_length(min_length, max_length, "bytes")

    # 2. Calculation
    length = random.randint(min_length, max_length)
    return random.randbytes(length)
```

</details>

[▲ Back to top](#-table-of-contents)

---

### `randomize_decimal`

Generates a random `Decimal` with a fixed number of decimal places inside a range; use it where a
`float` is not exact enough (money, rates).

**Parameters:**
* `min_value` (*float | Decimal*, keyword-only, default `0.0`): Lower bound of the generated value
  (inclusive). Must be finite. A float is read the way it is written: 0.1 means Decimal('0.1').
* `max_value` (*float | Decimal*, keyword-only, default `1000.0`): Upper bound of the generated
  value (inclusive). Must be finite.
* `exponent` (*int*, keyword-only, default `-2`): Decimal precision exponent (e.g., -2 for
  hundredths). Must be non-positive.

**Returns:**
* `Decimal`: Random Decimal value with the given exponent, always inside [min_value, max_value].
  Every such value in the range is equally likely.

**Raises:**
* `RandomizeError` (`RANDOMIZE_PARAM_TYPE_ERROR`): `min_value` or `max_value` is not a `float`,
  `int` or `Decimal` (a `bool` is refused), or `exponent` is not an `int`.
* `RandomizeError` (`RANDOMIZE_PARAM_NOT_FINITE_ERROR`): A bound is `nan` or infinite.
* `RandomizeError` (`RANDOMIZE_PARAM_RANGE_ERROR`): `min_value` is greater than `max_value`.
* `RandomizeError` (`RANDOMIZE_PARAM_BOUNDS_ERROR`): `exponent` is positive.
* `RandomizeError` (`RANDOMIZE_PARAM_NO_VALUE_ERROR`): The range contains no value of the given
  exponent (`0.001` to `0.004` with `exponent=-2`).

**Example usage:**
```python
from decimal import Decimal

randomize_decimal(min_value=Decimal("1.00"), max_value=Decimal("1.00"))   # -> Decimal('1.00')
randomize_decimal(min_value=0.1, max_value=0.1, exponent=-1)              # -> Decimal('0.1')
randomize_decimal(min_value=1, max_value=3, exponent=0)                   # random: Decimal('1'), Decimal('2') or Decimal('3')
randomize_decimal(min_value=0.001, max_value=0.004)                       # -> raises: no value with exponent -2 in the range
```

**Why a grid and not rounding.** The values are `k * 10**exponent` inside the range, and every one
of them is equally likely, the bounds included when they lie on the grid. Rounding a random number
could land outside the range or favour the ends; a grid cannot.

**Why a float bound is read as written.** `0.1` means `Decimal('0.1')`, not the long binary value of
the float, so `min_value=0.1` is a bound you can reach.

<details>
<summary>🔍 Under the hood</summary>

```python
def randomize_decimal(
    *,
    min_value: float | Decimal = 0.0,
    max_value: float | Decimal = 1000.0,
    exponent: int = -2,
) -> Decimal:
    # 1. Validations
    if not (
        type(min_value) in (float, int)
        and type(max_value) in (float, int)
        and type(exponent) is int
        and abs(min_value) <= sys.float_info.max
        and abs(max_value) <= sys.float_info.max
        and min_value <= max_value
        and exponent <= 0
    ):
        validate_min_value_is_numeric(min_value, "decimal")
        validate_max_value_is_numeric(max_value, "decimal")
        validate_min_value_is_finite(min_value, "decimal")
        validate_max_value_is_finite(max_value, "decimal")
        validate_min_value_le_max_value(min_value, max_value, "decimal")
        validate_exponent_is_int(exponent)
        validate_exponent_is_non_positive(exponent)

    # 2. Grid of values with the given exponent inside the range
    lower = to_decimal(min_value)
    upper = to_decimal(max_value)
    scale = 10 ** (-exponent)

    first, last = get_grid_bounds(lower.as_integer_ratio(), upper.as_integer_ratio(), scale)

    # 3. Empty grid
    if first > last:
        raise_no_value_in_range("decimal", min_value, max_value, "exponent", exponent)

    # 4. Calculation
    return Decimal(f"{random.randint(first, last)}E{exponent}")
```

</details>

> 💡 A bound beyond the size of a float (`10**400`, `Decimal('1E+400')`) is fine for
> `randomize_decimal`; `randomize_float` refuses it.

[▲ Back to top](#-table-of-contents)

---

### `randomize_float`

Generates a random `float` with a fixed number of decimal places inside a range.

**Parameters:**
* `min_value` (*float*, keyword-only, default `0.0`): Lower bound of the generated value
  (inclusive). Must be finite.
* `max_value` (*float*, keyword-only, default `1000.0`): Upper bound of the generated value
  (inclusive). Must be finite.
* `ndigits` (*int*, keyword-only, default `2`): Number of decimal places of the generated value.

**Returns:**
* `float`: Random float with at most ndigits decimal places, always inside [min_value, max_value].
  Every such value in the range is equally likely.

**Raises:**
* `RandomizeError` (`RANDOMIZE_PARAM_TYPE_ERROR`): `min_value` or `max_value` is not a `float` or an
  `int` (a `bool` and a `Decimal` are refused), or `ndigits` is not an `int`.
* `RandomizeError` (`RANDOMIZE_PARAM_NOT_FINITE_ERROR`): A bound is `nan`, infinite or too big to be
  a `float`.
* `RandomizeError` (`RANDOMIZE_PARAM_RANGE_ERROR`): `min_value` is greater than `max_value`.
* `RandomizeError` (`RANDOMIZE_PARAM_BOUNDS_ERROR`): `ndigits` is negative.
* `RandomizeError` (`RANDOMIZE_PARAM_NO_VALUE_ERROR`): The range contains no value with `ndigits`
  decimal places (`0.001` to `0.004` with `ndigits=2`).

**Example usage:**
```python
randomize_float(min_value=0.1, max_value=0.1, ndigits=1)    # -> 0.1
randomize_float(min_value=1, max_value=3, ndigits=0)        # random: 1.0, 2.0 or 3.0
randomize_float(min_value=0.1, max_value=0.5, ndigits=1)    # random: one of 0.1, 0.2, 0.3, 0.4, 0.5
randomize_float(min_value=0.001, max_value=0.004)           # -> raises: no value with 2 decimal places in the range
```

**Why a grid and not rounding.** The result is one of the values `k / 10**ndigits` inside the range,
and each is equally likely. A result is therefore never outside `[min_value, max_value]`, and the
bounds are as likely as any other value (`0.1` to `0.5` with `ndigits=1` includes both `0.1` and
`0.5`).

<details>
<summary>🔍 Under the hood</summary>

```python
def randomize_float(
    *,
    min_value: float = 0.0,
    max_value: float = 1000.0,
    ndigits: int = 2,
) -> float:
    # 1. Validations
    if not (
        type(min_value) in (float, int)
        and type(max_value) in (float, int)
        and type(ndigits) is int
        and abs(min_value) <= sys.float_info.max
        and abs(max_value) <= sys.float_info.max
        and min_value <= max_value
        and ndigits >= 0
    ):
        validate_min_value_is_numeric(min_value, "float")
        validate_max_value_is_numeric(max_value, "float")
        validate_min_value_is_finite(min_value, "float")
        validate_max_value_is_finite(max_value, "float")
        validate_min_value_le_max_value(min_value, max_value, "float")
        validate_ndigits_is_int(ndigits)
        validate_ndigits_is_non_negative(ndigits)

    # 2. Grid of values with ndigits decimal places inside the range
    lower = float(min_value)
    upper = float(max_value)
    scale = 10 ** ndigits

    first, last = get_grid_bounds(lower.as_integer_ratio(), upper.as_integer_ratio(), scale)

    # 3. Grid points that are the bound itself as a float (0.1 is a legal bound,
    #    although the float 0.1 is a little bigger than the decimal 0.1)
    if (first - 1) / scale >= lower:
        first -= 1
    if (last + 1) / scale <= upper:
        last += 1

    # 4. Empty grid
    if first > last:
        raise_no_value_in_range("float", min_value, max_value, "ndigits", ndigits)

    # 5. Calculation
    return random.randint(first, last) / scale
```

</details>

> 💡 Both bounds must be finite and fit into a `float`; `min_value=-1e308, max_value=1e308` is
> allowed.

[▲ Back to top](#-table-of-contents)

---

### `randomize_int`

Generates a random `int` inside a range, both bounds included.

**Parameters:**
* `min_value` (*int*, keyword-only, default `0`): Lower bound (inclusive).
* `max_value` (*int*, keyword-only, default `1000`): Upper bound (inclusive).

**Returns:**
* `int`: Random integer from the interval [min_value, max_value].

**Raises:**
* `RandomizeError` (`RANDOMIZE_PARAM_TYPE_ERROR`): `min_value` or `max_value` is not an `int` (a
  `bool` is refused).
* `RandomizeError` (`RANDOMIZE_PARAM_RANGE_ERROR`): `min_value` is greater than `max_value`.

**Example usage:**
```python
randomize_int(min_value=7, max_value=7)      # -> 7
randomize_int(min_value=-2, max_value=2)     # random: -2, -1, 0, 1 or 2
randomize_int(min_value=5, max_value=1)      # -> raises: min_value is greater than max_value
```

<details>
<summary>🔍 Under the hood</summary>

```python
def randomize_int(
    *,
    min_value: int = 0,
    max_value: int = 1000
) -> int:
    # 1. Validations
    if not (
        type(min_value) is int
        and type(max_value) is int
        and min_value <= max_value
    ):
        validate_min_value_is_int(min_value)
        validate_max_value_is_int(max_value)
        validate_min_value_le_max_value(min_value, max_value, "int")

    # 2. Calculation
    return random.randint(min_value, max_value)
```

</details>

[▲ Back to top](#-table-of-contents)

---

### `randomize_str`

Generates a random `str` of a length in a range, built from an alphabet.

**Parameters:**
* `min_length` (*int*, keyword-only, default `5`): Minimum string length.
* `max_length` (*int*, keyword-only, default `15`): Maximum string length.
* `alphabet` (*str*, keyword-only, default `string.ascii_letters + string.digits`): Set of
  characters used to build the string.

**Returns:**
* `str`: Random string with length between min_length and max_length.

**Raises:**
* `RandomizeError` (`RANDOMIZE_PARAM_TYPE_ERROR`): `min_length` or `max_length` is not an `int` (a
  `bool` is refused).
* `RandomizeError` (`RANDOMIZE_PARAM_BOUNDS_ERROR`): `min_length` or `max_length` is negative.
* `RandomizeError` (`RANDOMIZE_PARAM_RANGE_ERROR`): `min_length` is greater than `max_length`.
* `RandomizeError` (`RANDOMIZE_PARAM_TYPE_ERROR`): `alphabet` is not a `str`.
* `RandomizeError` (`RANDOMIZE_STR_EMPTY_ALPHABET_ERROR`): `alphabet` is an empty string.

**Example usage:**
```python
randomize_str(min_length=3, max_length=3, alphabet="a")    # -> 'aaa'
randomize_str(min_length=0, max_length=0)                  # -> ''
len(randomize_str())                                        # random: 5 to 15
randomize_str(alphabet="")                                  # -> raises: the alphabet is empty
```

<details>
<summary>🔍 Under the hood</summary>

```python
def randomize_str(
    *,
    min_length: int = 5,
    max_length: int = 15,
    alphabet: str = string.ascii_letters + string.digits,
) -> str:
    # 1. Validations
    if not (
        type(min_length) is int
        and type(max_length) is int
        and type(alphabet) is str
        and min_length >= 0
        and max_length >= 0
        and min_length <= max_length
        and len(alphabet) > 0
    ):
        validate_min_length_is_int(min_length, "str")
        validate_max_length_is_int(max_length, "str")
        validate_min_length_is_non_negative(min_length, "str")
        validate_max_length_is_non_negative(max_length, "str")
        validate_min_length_le_max_length(min_length, max_length, "str")
        validate_alphabet_is_str(alphabet)
        validate_alphabet_is_not_empty(alphabet)

    # 2. Calculation
    length = random.randint(min_length, max_length)
    return "".join(random.choices(alphabet, k=length))
```

</details>

[▲ Back to top](#-table-of-contents)

---

### Errors of this package

| Error name | Card | Wraps | Raised by | When |
|---|---|---|---|---|
| `RANDOMIZE_PARAM_TYPE_ERROR` | `RandomizeError` | `TypeError` | all six | A parameter has the wrong type; a `bool` is never a number. |
| `RANDOMIZE_PARAM_BOUNDS_ERROR` | `RandomizeError` | `ValueError` | `randomize_bool`, `randomize_bytes`, `randomize_decimal`, `randomize_float`, `randomize_str` | A probability is outside `0` to `1`, a length is negative, `exponent` is positive or `ndigits` is negative. |
| `RANDOMIZE_PARAM_RANGE_ERROR` | `RandomizeError` | `ValueError` | all but `randomize_bool` | A minimum is greater than its maximum. |
| `RANDOMIZE_PARAM_NOT_FINITE_ERROR` | `RandomizeError` | `ValueError` | `randomize_decimal`, `randomize_float` | A bound is `nan`, infinite (or too big for a `float`). |
| `RANDOMIZE_PARAM_NO_VALUE_ERROR` | `RandomizeError` | `ValueError` | `randomize_decimal`, `randomize_float` | The range contains no value with the requested decimal places. |
| `RANDOMIZE_STR_EMPTY_ALPHABET_ERROR` | `RandomizeError` | `ValueError` | `randomize_str` | `alphabet` is an empty string. |

[⬅️ Back to main README](../../README.md#-primitives--basic-values)
