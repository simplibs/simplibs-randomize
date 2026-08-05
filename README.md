# 🎲 `simplibs-randomize`

[![PyPI](https://img.shields.io/pypi/v/simplibs-randomize)](https://pypi.org/project/simplibs-randomize/) 
[![Python](https://img.shields.io/badge/python-3.11%2B-blue)](https://www.python.org/downloads/) 
[![Licence](https://img.shields.io/badge/licence-MIT-green)](https://github.com/simplibs/simplibs-randomize/blob/main/LICENSE)

**Generate realistic test data effortlessly from Type Hints.**

A zero-friction Python library for generating randomized mock values directly from type annotations, custom domain types, and generic structures. Fully configurable, extensible, and isolated.

```python
from simplibs.randomize import randomize

# Generate values instantly for standard primitives, complex type hints, and collections
randomize(int)                         # -> 42
randomize(list[str])                   # -> ["alpha", "bravo", "charlie"]
randomize(dict[str, Union[int, bool]]) # -> {"key_x": 105, "key_y": True}

```

---

## 🧭 The Core Philosophy

Writing realistic test fixtures or mock data generation code is often tedious and error-prone. Developers repeatedly build ad-hoc custom generators or wrestle with overly rigid mocking frameworks.

`simplibs-randomize` bridges this gap by acting as a **Type-Aware Randomization Engine**. Pass any standard Python type, generic type hint (`Union`, `Literal`, `Optional`), or custom class, and receive a valid instance instantly. It provides global registries for enterprise defaults while giving you fine-grained, thread-safe local overrides whenever your tests demand precision.

---

## 📦 Installation

```bash
pip install simplibs-randomize

```

---

## 🚀 Core Interfaces & Features

Knihovna nabízí flexibilní způsoby přístupu k náhodným datům – od přímého volání dedikovaných generátorů přes dynamické vyhledávání až po zastřešující fasádu a hromadné spracování.

### 1. Standalone Randomizers & Dispatcher

Pokud přesně víte, jaký typ potřebujete vygenerovat, můžete použít přímo dedikované generátorové funkce (např. `randomize_int`, `randomize_str`, `randomize_datetime`).

Pokud pracujete dynamicky, funkce **`get_randomizer(value_type)`** projde 5-krokovou vyhledávací hierarchii a vrátí odpovídající generátor pro zadaný typ, aniž by jej ihned spustila.

```python
from simplibs.randomize import get_randomizer, randomize_int

# Direct generator call
number = randomize_int(min_val=10, max_val=50)

# Dynamic generator lookup
generator_func = get_randomizer(int)
number = generator_func()

```

➡️ [Detailní dokumentace všech randomizérů a vyhledávače (README_RANDOMIZERS.md)](https://www.google.com/search?q=docs/README_RANDOMIZERS.md)

---

### 2. High-Level Operations: `randomize` & `bulk_randomizer`

Pro nejvyšší pohodlí nabízí knihovna dvě hlavní operativní rozhraní:

* **`randomize(value_type, **kwargs)`**: Hlavní fasádní funkce, která v jednom kroku vyhledá vhodný generátor a okamžitě vygeneruje hodnotu.
* **`bulk_randomizer(...)`**: Umožňuje hromadné zadávání a generování dat pro více typů či struktur najednou (sekvenčně i pomocí mapování).

```python
from simplibs.randomize import randomize, bulk_randomizer

# Instant single-value generation
user_id = randomize(int)

# Bulk generation
results = bulk_randomizer([int, str, bool])
# -> [84, "k9XpL", False]

```

➡️ [Detailní dokumentace funkcí randomize, get_randomizer a bulk_randomizer (README_MAIN_FUNCTIONS.md)](https://www.google.com/search?q=docs/README_MAIN_FUNCTIONS.md)

---

## 📚 Registry Search Order & Custom Dictionaries

Kdykoliv požadujete vygenerování typu skrze `randomize()` nebo `get_randomizer()`, knihovna prochází dostupné registry v tomto přísně definovaném pořadí:

```
┌────────────────────────────────────────────────────────┐
│ 1. USER_RANDOMIZERS (Explicit exact-type mapping)     │
└───────────────────────────┬────────────────────────────┘
                            │ (if not found)
                            ▼
┌────────────────────────────────────────────────────────┐
│ 2. SUBCLASSES_RANDOMIZERS (Subclass / MRO lookup)      │
└───────────────────────────┬────────────────────────────┘
                            │ (if not found)
                            ▼
┌────────────────────────────────────────────────────────┐
│ 3. ALL_DEFAULT_RANDOMIZERS (Built-in system defaults) │
└────────────────────────────────────────────────────────┘

```

Uživatelé mají možnost registrovat vlastní generátory do doplňkových slovníků:

* **`USER_RANDOMIZERS`**: Pro přesné typové shody (bez prohledávání podtříd).
* **`SUBCLASSES_RANDOMIZERS`**: Pro typy vyžadující kontrolu dědičnosti (`issubclass` / MRO).

*(Jedna třída či generátor může být současně zaregistrován v obou slovnících).*

➡️ [Detailní popis práce s uživatelskými slovníky a vlastními generátory (README_CUSTOM_REGISTRIES.md)](https://www.google.com/search?q=docs/README_CUSTOM_REGISTRIES.md)

➡️ [Kompletní přehled všech vnitřních slovníků knihovny (README_DICTIONARIES_OVERVIEW.md)](https://www.google.com/search?q=docs/README_DICTIONARIES_OVERVIEW.md)

---

## 🔒 Isolated Contexts: `LocalRandomizers`

Pokud potřebujete upravit pravidla generování pouze pro konkrétní část kódu nebo testovací případ – aniž byste ovlivnili globální stav aplikace – knihovna nabízí třídu **`LocalRandomizers`**.

Lokální registry mají **vždy přednost před globálními slovníky** a změny v nich provedené se do globálního prostředí nikterak nepropisují.

```python
from simplibs.randomize import LocalRandomizers

local_reg = LocalRandomizers()
local_reg.set_user_randomizer(str, lambda: "TEST_OVERRIDE")

# Uses local rule for str, falls back to global for int
val_str = local_reg.randomize(str) # -> "TEST_OVERRIDE"

```

➡️ [Detailní průvodce třídou LocalRandomizers (README_LOCAL_RANDOMIZERS.md)](https://www.google.com/search?q=docs/README_LOCAL_RANDOMIZERS.md)

---

## ☯️ About simplibs

All libraries in the **simplibs** (Simple Libraries) ecosystem share a common engineering philosophy:

* **Dyslexia-friendly:**
We actively minimize cognitive load. Code is atomized into small, self-contained units, files are named directly after the logical task they perform, and explanations describe *why* something is designed, not just *what* it is.
* **Programmer's Zen:**
Nothing should be missing, and nothing should be superfluous. We value clean execution paths and robust, understandable code architectures over rushed, messy feature sets.
* **Defensive Style:**
We actively anticipate edge cases and failure modes so that only safe operational paths remain. Our code is built to degrade gracefully rather than crash unexpectedly.
* **Minimalism:**
Find the most direct path to the goal in as few operational steps as possible without taking shortcuts on safety, readability, or completeness.
* **Code as Craft:**
Code should be pleasant to look at, readable at a glance, and evoke structural harmony. We treat software engineering as a precision trade.

---

### 🤝 Contributing & Community

This is an **open-source project** built with love and care. We strongly believe in community collaboration and welcome any feedback, bug reports, or feature ideas!

* **Want to contribute?** Feel free to open an Issue or submit a Pull Request.
* **Want to get in touch?** If you'd like to discuss the project further, collaborate, or just say hello, feel free to open a GitHub Issue or start a Discussion.

---

### 📝 License

This library is released under the **MIT License**. Build great things!

---

[▲ Back to Top](https://www.google.com/search?q=%23simplibs-randomize)
