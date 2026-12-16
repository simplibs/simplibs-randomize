# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/),
and this project adheres to [Semantic Versioning](https://semver.org/).

---

## [1.0.0] - 2026-12-16

### 🔄 Changed

#### Exceptions

* **Breaking:** every error name now starts with `RANDOMIZE_`, names the area and ends with `_ERROR`; renamed (old → new): `INVALID PARAMETER TYPE` → `RANDOMIZE_PARAM_TYPE_ERROR`, `PARAMETER OUT OF BOUNDS` → `RANDOMIZE_PARAM_BOUNDS_ERROR`, `INVALID RANGE` → `RANDOMIZE_PARAM_RANGE_ERROR`, `NON_FINITE_BOUND` → `RANDOMIZE_PARAM_NOT_FINITE_ERROR`, `NO_VALUE_IN_RANGE` → `RANDOMIZE_PARAM_NO_VALUE_ERROR`, `INVALID TARGET TYPE` → `RANDOMIZE_TYPE_ORIGIN_ERROR`, `INVALID TYPE ARGUMENTS` → `RANDOMIZE_TYPE_ARGS_ERROR`, `EMPTY UNION` → `RANDOMIZE_UNION_EMPTY_ERROR`, `EMPTY ENUM` → `RANDOMIZE_ENUM_EMPTY_ERROR`, `INVALID ENUM MEMBER` → `RANDOMIZE_ENUM_INVALID_MEMBER_ERROR`, `NO AVAILABLE MEMBERS` → `RANDOMIZE_ENUM_NO_MEMBERS_LEFT_ERROR`, `EMPTY LITERAL` → `RANDOMIZE_LITERAL_EMPTY_ERROR`, `MIN_LENGTH_NOT_REACHED` → `RANDOMIZE_COLLECTION_MIN_LENGTH_ERROR`, `TUPLE_LENGTH_NOT_ALLOWED` → `RANDOMIZE_TUPLE_LENGTH_NOT_ALLOWED_ERROR`, `MIXED_TIMEZONE_AWARENESS` → `RANDOMIZE_DATETIME_TIMEZONE_MIX_ERROR`, `EMPTY ALPHABET` → `RANDOMIZE_STR_EMPTY_ALPHABET_ERROR`, `INVALID EXTENSION FORMAT` → `RANDOMIZE_PATH_EXTENSION_ERROR`, `RANDOMIZER_NOT_FOUND` → `RANDOMIZE_RESOLVE_NOT_FOUND_ERROR`, `RANDOMIZER_EXECUTION_FAILED` → `RANDOMIZE_RESOLVE_EXECUTION_FAILED_ERROR`, `REGISTRY KEY NOT FOUND` → `RANDOMIZE_REGISTRY_KEY_NOT_FOUND_ERROR`, `POP KEY NOT FOUND` → `RANDOMIZE_REGISTRY_POP_NOT_FOUND_ERROR`, `INVALID REGISTRATION KEY` → `RANDOMIZE_REGISTRY_INVALID_KEY_ERROR`, `CANNOT DELETE DEFAULT RANDOMIZER` → `RANDOMIZE_REGISTRY_DELETE_DEFAULT_ERROR`, `CANNOT DELETE GLOBAL RANDOMIZER LOCALLY` → `RANDOMIZE_REGISTRY_DELETE_GLOBAL_ERROR`, `INVALID RANDOMIZER TYPE` → `RANDOMIZE_REGISTRY_INVALID_RANDOMIZER_ERROR`, `INVALID KWARGS KEY TYPE IN BULK SPECIFICATION` → `RANDOMIZE_BULK_KWARGS_KEY_ERROR`, `INVALID DECORATOR PARAMETER TYPE` → `RANDOMIZE_DECORATOR_PARAM_ERROR`
* Error names: `RANDOMIZE_PARAM_TYPE_ERROR`, `RANDOMIZE_PARAM_BOUNDS_ERROR`, `RANDOMIZE_PARAM_RANGE_ERROR`, `RANDOMIZE_PARAM_NOT_FINITE_ERROR`, `RANDOMIZE_PARAM_NO_VALUE_ERROR`, `RANDOMIZE_TYPE_ORIGIN_ERROR`, `RANDOMIZE_TYPE_ARGS_ERROR`, `RANDOMIZE_UNION_EMPTY_ERROR`, `RANDOMIZE_ENUM_EMPTY_ERROR`, `RANDOMIZE_ENUM_INVALID_MEMBER_ERROR`, `RANDOMIZE_ENUM_NO_MEMBERS_LEFT_ERROR`, `RANDOMIZE_LITERAL_EMPTY_ERROR`, `RANDOMIZE_COLLECTION_MIN_LENGTH_ERROR`, `RANDOMIZE_TUPLE_LENGTH_NOT_ALLOWED_ERROR`, `RANDOMIZE_DATETIME_TIMEZONE_MIX_ERROR`, `RANDOMIZE_STR_EMPTY_ALPHABET_ERROR`, `RANDOMIZE_PATH_EXTENSION_ERROR`, `RANDOMIZE_RESOLVE_NOT_FOUND_ERROR`, `RANDOMIZE_RESOLVE_EXECUTION_FAILED_ERROR`, `RANDOMIZE_REGISTRY_INVALID_KEY_ERROR`, `RANDOMIZE_REGISTRY_INVALID_RANDOMIZER_ERROR`, `RANDOMIZE_REGISTRY_KEY_NOT_FOUND_ERROR`, `RANDOMIZE_REGISTRY_DELETE_DEFAULT_ERROR`, `RANDOMIZE_REGISTRY_DELETE_GLOBAL_ERROR`, `RANDOMIZE_REGISTRY_POP_NOT_FOUND_ERROR`, `RANDOMIZE_BULK_KWARGS_KEY_ERROR`, `RANDOMIZE_DECORATOR_PARAM_ERROR`
* The text of `RANDOMIZE_RESOLVE_EXECUTION_FAILED_ERROR` gives the advice about the keyword arguments first and the context has a line `Accepted signature: …`

#### Behaviour

* **Breaking:** `randomize_enum`, `randomize_literal` and `randomize_union` require their type parameter; the bare `Enum`, `Literal` and `Union` raise `RANDOMIZE_ENUM_EMPTY_ERROR`, `RANDOMIZE_LITERAL_EMPTY_ERROR` and `RANDOMIZE_UNION_EMPTY_ERROR` instead of giving `None`
* **Breaking:** `randomize_set` and `randomize_dict` raise `RANDOMIZE_COLLECTION_MIN_LENGTH_ERROR` when `min_length` different items cannot be made, instead of returning a shorter result; `max_attempts` counts the consecutive duplicates and restarts after every new item
* **Breaking:** `randomize_tuple` knows two shapes, `tuple[T, ...]` of a variable length and a fixed shape such as `tuple[int, str]` and `tuple[()]`; `min_length` and `max_length` default to `None`, and giving them for a fixed shape raises `RANDOMIZE_TUPLE_LENGTH_NOT_ALLOWED_ERROR`
* **Breaking:** `randomize_float` and `randomize_decimal` choose from the values `k / 10**ndigits` (`k * 10**exponent`) inside the range, each equally likely, instead of rounding; a range with no such value raises `RANDOMIZE_PARAM_NO_VALUE_ERROR`
* **Breaking:** the bounds of `randomize_float` and `randomize_decimal` must be finite (`RANDOMIZE_PARAM_NOT_FINITE_ERROR`); a float bound must also fit into a `float`
* `randomize_decimal` accepts `Decimal`, `int` and `float` bounds; a `float` is read as it is written, so `0.1` means `Decimal('0.1')`
* `true_probability` and `none_probability` accept an `int` (`0` and `1`); a `bool` is refused as a number everywhere
* `randomize_path`: `directory=None` means `tempfile.gettempdir()` instead of `/tmp`
* `randomize_datetime`: one naive and one aware bound raise `RANDOMIZE_DATETIME_TIMEZONE_MIX_ERROR`; the result is `start` plus whole seconds, and a range shorter than a second is drawn in microseconds
* A lookup by subclass uses the nearest registered base class whatever the order of registration; a local registration beats a global one only for the same class
* `pop` of `RandomizersRegistry` and of `LocalRegistry` works with overrides only; a default key behaves like a missing key
* `_CURRENT_REGISTRY` is now `CURRENT_REGISTRY` (in `simplibs.randomize.registry.state`)
* Only the root of the package has `__all__`; the sub-packages lost theirs

### ✨ Added

* `Annotated[T, …]` is looked up and generated as `T`, also inside collections and unions
* `randomize_dict(..., max_attempts=50)`
* A custom randomizer, a `LocalRegistry` and nested types work together: the items of `list[Color]`, the values of `dict[str, list[int]]` and the variants of a `Union` are generated by `randomize()`, so they keep their arguments
* `py.typed` is declared in `package-data`, so it is part of the built wheel

### 🐛 Fixed

* Nested types lost their arguments: `list[list[int]]` gave lists of strings and `list[Color]` gave `None`
* `get_randomizer` and `randomize` failed on an unhashable input such as `[int]` or `{}`
* The bare `typing.List`, `typing.Dict` and `typing.Set` were refused with `RANDOMIZE_TYPE_ARGS_ERROR`, while the bare `list`, `dict`, `set` and `typing.Tuple` worked; all of them are treated alike now
* `randomize_enum(..., exclude=iter(...))` ignored a one-shot iterator or generator, because the validations used it up
* `randomize_float` and `randomize_decimal` could return a value outside the range

### 📋 Improved

* `randomize_any` accepts everything `randomize()` accepts: generics and instances; an instance is a pattern, so `randomize_any(5)` gives a random `int`
* An item type without a randomizer is refused before anything is generated, for `randomize_list`, `randomize_set`, `randomize_dict`, `randomize_tuple`, `randomize_union` and `randomize_any`
* One `LocalRegistry` instance is safe for many threads and asyncio tasks, also when it is entered again inside its own block
* Documentation: the main `README.md` follows the guide, and `docs/` mirrors the package (`randomizers/`, `registry/`, `tools/`) with one page per domain
* Tests: 100 % coverage and a mirror of the package in `tests/`; the `tests` badge in the README

### 🗑️ Removed

* `randomize_any(..., validate=True)`: the choices are always checked
* `UNSUPPORTED CHOICE TYPES`, `NO GENERATABLE TYPES` and `UNSUPPORTED UUID VERSION`: the cases cannot occur any more

---

## [0.1.1] - 2026-09-07

### 🐛 Fixed

* **Root Exception `skip_locations` Field**:  
  Renamed `_skip_locations` to `skip_locations` in `RandomizeError` to align with the constructor contract of `simplibs-exception`. This ensures internal library stack frames are correctly filtered out from tracebacks, pointing diagnostics directly to user code.

### 📋 Improved

* **Core Dependency Update**:  
  Upgraded `simplibs-exception` to `1.0.2` to resolve type checker warnings (`PyTypeChecker`) when using context-managed test helpers.

---

## [0.1.0] - 2026-08-12

### ✨ Added

#### Core Functions

* `randomize(value_type, **kwargs)` — primary facade resolving and generating a random value for any type hint in one call
* `get_randomizer(value_type)` — resolution dispatcher returning the matching generator callable without executing it
* `bulk_randomizer(*items, get_randomizers=False)` — batch generation across multiple type specifications, supporting both positional and dictionary-shaped input

#### Standalone Randomizers

* Primitives: `randomize_bool`, `randomize_bytes`, `randomize_decimal`, `randomize_float`, `randomize_int`, `randomize_str`
* Special: `randomize_path`, `randomize_uuid`
* Temporal: `randomize_date`, `randomize_datetime`, `randomize_time`, `randomize_timedelta`

#### Type-Aware Randomizers

* Collections: `randomize_dict`, `randomize_list`, `randomize_set`, `randomize_tuple`
* Structural: `randomize_enum`, `randomize_literal`, `randomize_union`

#### Meta Types

* `randomize_any(*choices, validate=True)` — generic value generation across candidate types
* `get_none()` — explicit `None` generator for meta-type resolution

#### Registry & Scoping System

* `RegistryBase` — shared abstract foundation (`MutableMapping` + context-manager protocol)
* `RandomizersRegistry` — concrete registry class powering both the global singleton and fully standalone instances
* `LocalRegistry` — isolated, scoped registry with transparent three-tier fallback (`local_user` → `global_user` → `defaults`)
* `RANDOMIZERS` — ready-to-use global singleton, with exported helper functions (`add_randomizer`, `add_randomizers`, `remove_randomizer`, `remove_randomizers`, `reset_randomizers`, `subclass_search`)
* `_CURRENT_REGISTRY` / `get_current_registry()` — `ContextVar`-backed active-registry resolution, enabling thread-safe and async-safe local overrides without manual registry passing
* `ALL_DEFAULT` — immutable (`MappingProxyType`) built-in dictionary structure backing every registry's fallback layer

#### Extensibility

* `@value_type_name(param_name)` — decorator enabling custom randomizers to automatically receive the resolved target type hint as a keyword argument
* Full support for registering custom randomizers, both globally (`RANDOMIZERS.add(...)`) and locally (`LocalRegistry`), including automatic subclass (`issubclass`) indexing

#### Exceptions

* `RandomizeError` — single base exception for the library, built on `simplibs.exception.SimpleException`, producing structured, actionable diagnostic output instead of bare tracebacks
* Dual catchability: every raised error is catchable via `RandomizeError`, and additionally via a native exception type (e.g. `TypeError`, `KeyError`) when one is supplied at the raise site

#### Documentation

* Full method-by-method reference documentation for every randomizer, registry class, and core function
* Dedicated documentation for the registry architecture, the `RANDOMIZERS` singleton, and the context-state mechanism
* Complete built-in randomizer quick-reference table

#### Quality Assurance

* Test suite covering randomizers, registries, context-scoping, and core resolution functions
* Unit and integration tests validating fallback precedence, subclass resolution, and error handling

#### Dependencies

* `simplibs-exception` — structured exception framework underlying `RandomizeError`
* `simplibs-sentinels` — sentinel values (`UNSET`) for distinguishing unset arguments from `None`

---

## Legend

* 🔄 **Changed** — modifications to existing functionality
* ✨ **Added** — new features and components
* 🐛 **Fixed** — bug fixes
* 📋 **Improved** — enhancements to existing features
* ⚠️ **Deprecated** — deprecated functionality (not used yet in this project)
* 🗑️ **Removed** — removed functionality (not used yet in this project)