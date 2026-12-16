# 🧷 `randomize/special` — Paths and UUIDs

Two functions for values that are not plain numbers or text: a file path and a UUID.

```python
from simplibs.randomize import randomize_path, randomize_uuid
```

| You want … | Use |
|---|---|
| a path for a file, without creating it | `randomize_path` |
| a unique identifier | `randomize_uuid` |

---

## A note on what is not done

`randomize_path` only builds a `Path`. It does not create the file or the directory, does not check
that the name is free and does not resolve it, so it is safe to call anywhere, including with a
directory that does not exist.

---

## 🧭 Table of Contents

* [`randomize_path`](#randomize_path)
* [`randomize_uuid`](#randomize_uuid)
* [Errors of this package](#errors-of-this-package)

[⬅️ Back to main README](../../README.md#-special--paths-and-uuids)

---

### `randomize_path`

Generates a random file path without touching the disk; use it where a test needs a path that does
not have to exist.

**Parameters:**
* `directory` (*str | Path | None*, keyword-only, default `None`): Directory where the path should
  reside. None means the temporary directory of the system (tempfile.gettempdir()), e.g. "/tmp" on
  Linux or the Temp folder of the user on Windows.
* `extension` (*str*, keyword-only, default `'.txt'`): File extension (including leading dot).
* `name_length` (*int*, keyword-only, default `10`): Length of the randomly generated base filename.

**Returns:**
* `Path`: Path object composed of directory / random_name + extension.

**Raises:**
* `RandomizeError` (`RANDOMIZE_PARAM_TYPE_ERROR`): `directory` is not a `str`, a `Path` or `None`,
  `extension` is not a `str`, or `name_length` is not an `int` (a `bool` is refused).
* `RandomizeError` (`RANDOMIZE_PATH_EXTENSION_ERROR`): `extension` does not start with a dot (an
  empty string included).
* `RandomizeError` (`RANDOMIZE_PARAM_BOUNDS_ERROR`): `name_length` is less than `1`.

**Example usage:**
```python
from pathlib import Path

randomize_path(directory="/data", extension=".csv", name_length=3).suffix           # -> '.csv'
randomize_path(directory=Path("/data"), name_length=5).parent.as_posix()            # -> '/data'
len(randomize_path(name_length=8).stem)                                              # -> 8
randomize_path(extension="csv")                                                      # -> raises: the extension must start with a dot
```

**Why `directory=None` is the temporary directory.** The default is `tempfile.gettempdir()` read at
the moment of the call: `/tmp` on Linux, the `Temp` folder of the user on Windows. A fixed `/tmp`
would be a path that does not exist on Windows.

**Why a path that does not exist.** Nothing is created, checked or reserved. Two calls give two
different names, but the library does not look whether a file of that name is already there.

<details>
<summary>🔍 Under the hood</summary>

```python
def randomize_path(
    *,
    directory: str | Path | None = None,
    extension: str = ".txt",
    name_length: int = 10,
) -> Path:
    # 1. Validations
    if not (
        (directory is None or type(directory) is str or isinstance(directory, Path))
        and type(extension) is str
        and extension.startswith(".")
        and type(name_length) is int
        and name_length > 0
    ):
        validate_directory_is_str_path_or_none(directory)
        validate_extension_is_str(extension)
        validate_extension_starts_with_dot(extension)
        validate_name_length_is_int(name_length)
        validate_name_length_is_positive(name_length)

    # 2. Calculation
    name = "".join(random.choices(string.ascii_lowercase, k=name_length))
    base_directory = Path(tempfile.gettempdir()) if directory is None else Path(directory)

    return base_directory / f"{name}{extension}"
```

</details>

> 💡 The name is made of lower-case ASCII letters only; the extension is appended as it is, so
> `.tar.gz` stays whole.

[▲ Back to top](#-table-of-contents)

---

### `randomize_uuid`

Generates a random version 4 `uuid.UUID`.

**Returns:**
* `uuid.UUID`: Random UUID object (version 4).

**Raises:** nothing of its own.

**Example usage:**
```python
import uuid

randomize_uuid().version                       # -> 4
isinstance(randomize_uuid(), uuid.UUID)        # -> True
```

**Under the hood:**
```python
def randomize_uuid() -> uuid.UUID:
    return uuid.uuid4()
```

[▲ Back to top](#-table-of-contents)

---

### Errors of this package

| Error name | Card | Wraps | Raised by | When |
|---|---|---|---|---|
| `RANDOMIZE_PARAM_TYPE_ERROR` | `RandomizeError` | `TypeError` | `randomize_path` | `directory`, `extension` or `name_length` has the wrong type. |
| `RANDOMIZE_PATH_EXTENSION_ERROR` | `RandomizeError` | `ValueError` | `randomize_path` | `extension` does not start with a dot. |
| `RANDOMIZE_PARAM_BOUNDS_ERROR` | `RandomizeError` | `ValueError` | `randomize_path` | `name_length` is less than `1`. |

`randomize_uuid` raises nothing of its own.

[⬅️ Back to main README](../../README.md#-special--paths-and-uuids)
