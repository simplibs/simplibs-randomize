# ⚙️ Core Operations & Pipeline Reference

Tento dokument detailně popisuje tři hlavní funkce balíčku `simplibs.randomize`, které tvoří výsadní operativní rozhraní celé knihovny:

* **`get_randomizer(value_type)`**: Vyhledávací dispečer pro získání příslušného generátoru.
* **`randomize(value_type, **kwargs)`**: Zastřešující fasáda pro přímé vygenerování náhodné hodnoty.
* **`bulk_randomizer(*items, get_randomizers=False)`**: Hromadné zpracování více typových specifikací najednou.

---

## 🧭 Obsah (Table of Contents)

- [1. `get_randomizer`](#1-get_randomizer)
  - [Popis a účel](#popis-a-účel)
  - [Parametry a návratová hodnota](#parametry-a-návratová-hodnota)
  - [Příklad použití](#příklad-použití)
  - [Pohled pod pokličku: 5-kroková vyhledávací pipeline](#pohled-pod-pokličku-5-kroková-vyhledávací-pipeline)
- [2. `randomize`](#2-randomize)
  - [Popis a účel](#popis-a-účel-1)
  - [Parametry a návratová hodnota](#parametry-a-návratová-hodnota-1)
  - [Výjimky](#výjimky)
  - [Příklad použití](#příklad-použití-1)
  - [Pohled pod pokličku: Exekuční proces a vkládání metadat](#pohled-pod-pokličku-exekuční-proces-a-vkládání-metadat)
- [3. `bulk_randomizer`](#3-bulk_randomizer)
  - [Popis a účel](#popis-a-účel-2)
  - [Parametry a návratová hodnota](#parametry-a-návratová-hodnota-2)
  - [Příklady použití (Sekvence i Slovník)](#příklady-použití-sekvence-i-slovník)
  - [Pohled pod pokličku: Vnitřní rozklad a zpracování Kwargs](#pohled-pod-pokličku-vnitřní-rozklad-a-zpracování-kwargs)

---

## 1. `get_randomizer`

### Popis a účel
Funkce `get_randomizer` slouží jako vyhledávací dispečer systému. Na základě zadané typové nápovědy, třídy nebo objektu prohledá dostupné registry a vrátí odpovídající callable generátor (funkci), **aniž by vygenerovanou hodnotu ihned spouštěla**. Pokud generátor pro daný typ neexistuje nebo je vstup `None`, bezpečně vrátí `None`.

### Parametry a návratová hodnota
- **`value_type`** (*Any*, optional): Typová nápověda, třída nebo objekt, pro který se má vyhledat randomizér. Výchozí hodnota je `None`.
- **Návratová hodnota** (*Callable | None*): Spustitelná funkce generátoru, nebo `None`, pokud nebyl nalezen žádný odpovídající randomizér.

### Příklad použití
```python
from simplibs.randomize import get_randomizer

# Získání generátoru pro int bez jeho okamžitého spuštění
int_generator = get_randomizer(int)
if int_generator:
    value = int_generator(min_value=10, max_value=20)

# Získání generátoru pro složitější typ
list_generator = get_randomizer(list[str])

```

### Pohled pod pokličku: 5-kroková vyhledávací pipeline

Při vyhledávání se postupuje podle následující striktně definované logiky:

```python
# 1. Filter out None value
if value_type is None:
    return None

# 2. Direct key lookup
if value_type in GLOBAL_RANDOMIZERS:
    return GLOBAL_RANDOMIZERS[value_type]

# 3. Origin type lookup (for generic type hints like list[int], dict[str, Any])
_origin = get_origin(value_type)
if _origin is not None and _origin in GLOBAL_RANDOMIZERS:
    return GLOBAL_RANDOMIZERS[_origin]

# 4. Value type lookup (resolves types via type(value_type))
_value_type = type(value_type)
if _value_type in GLOBAL_RANDOMIZERS:
    return GLOBAL_RANDOMIZERS[_value_type]

# 5. Inheritance search (subclass lookup)
if SUBCLASSES_RANDOMIZERS:
    return SUBCLASSES_RANDOMIZERS.search(value_type)

# 6. Not found
return None

```

[▲ Zpět na obsah](https://www.google.com/search?q=%23-obsah-table-of-contents)

---

## 2. `randomize`

### Popis a účel

Hlavní vstupní fasáda celé knihovny. Funkce v jednom kroku vyhledá vhodný generátor (pomocí `get_randomizer`), automaticky do něj předá potřebná metadata (pokud generátor vyžaduje původní typovou nápovědu) a vrátí výslednou vygenerovanou náhodnou hodnotu.

### Parametry a návratová hodnota

* **`value_type`** (*Any*, optional): Požadovaný typ, typová nápověda nebo struktura (`int`, `str`, `list[int]`, `Union[int, str]`). Výchozí hodnota je `None`.
* **`**kwargs`** (*Any*): Doplňkové pojmenované parametry předávané přímo nalezenému generátoru (např. `min_value`, `max_length`).
* **Návratová hodnota** (*Any*): Vygenerovaná náhodná hodnota daného typu, nebo `None`, pokud je `value_type` roven `None`.

### Výjimky

* **`RandomizerNotFoundError`**: Vyvstane, pokud se pro zadaný `value_type` nepodaří dohledat žádný vyhovující generátor.
* **`RandomizerExecutionFailedError`**: Vyvstane, pokud během samotného běhu generátoru dojde k neočekávané chybě.

### Příklad použití

```python
from simplibs.randomize import randomize

# Jednoduché vygenerování základních typů
age = randomize(int, min_value=18, max_value=99)
name = randomize(str, min_length=5, max_length=10)

# Vygenerování složitých struktur
data = randomize(dict[str, list[int]])

```

### Pohled pod pokličku: Exekuční proces a vkládání metadat

> **Poznámka:** Vlastnost `_value_type_name` je v generátorech (které vyžadují přístup k plné typové nápovědě, např. kolekce nebo `Union`) definována pomocí speciálního dekorátoru `@value_type_name`. Funkce `randomize` ji automaticky rozpozná a vloží originální `value_type` do argumentů.

```python
# 1. Filter out None value input
if value_type is None:
    return None

# 2. Resolve randomizer callable or raise error
randomizer = get_randomizer(value_type)
if randomizer is None:
    raise_randomizer_not_found(value_type)

# 3. Inject value_type into kwargs via _value_type_name metadata (if present)
param_name = getattr(randomizer, "_value_type_name", None)
if param_name is not None:
    # kwargs.setdefault garantuje, že ručně předané kwargs mají přednost před automatickým vkládáním metadat
    kwargs.setdefault(param_name, value_type)

# 4. Compute and return generated value wrapped in error safety
try:
    return randomizer(**kwargs)

# 5. Handle unexpected runtime execution failure
except Exception as err:
    randomizer: Callable[..., Any]
    raise_randomizer_execution_failed(
        value_type=value_type,
        randomizer=randomizer,
        kwargs=kwargs,
        original_exception=err,
    )

```

[▲ Zpět na obsah](https://www.google.com/search?q=%23-obsah-table-of-contents)

---

## 3. `bulk_randomizer`

### Popis a účel

Funkce `bulk_randomizer` umožňuje hromadné vytváření hodnot pro více typových specifikací v jediném volání. Podporuje jak poziciované argumenty (vrací `tuple`), tak i předání jediného slovníku (vrací `dict` se zachovanými klíči).

### Parametry a návratová hodnota

* **`*items`** (*Any*): Jedna nebo více specifikací. Položkou může být buď samostatný `value_type`, nebo dvojice `(value_type, kwargs_mapping)`. Pokud je předán jediný slovník, položky se zpracují jako klíč-hodnota.
* **`get_randomizers`** (*bool*, optional): Pokud je nastaveno na `True`, funkce neprovádí generování hodnot, ale vrací samotné nalezené callable generátory. Výchozí je `False`.
* **Návratová hodnota** (*tuple | dict*): N-tice vygenerovaných hodnot/generátorů, nebo slovník se stejnými klíči jako na vstupu.

### Příklady použití (Sekvence i Slovník)

#### 1. Poziciované argumenty (vrací tuple)

```python
from simplibs.randomize import bulk_randomizer

# Kombinace typů a typů s vlastními kwargs (pomocí tuple)
age, name, price = bulk_randomizer(
    int,
    (str, {"min_length": 10, "max_length": 20}),
    (float, {"min_value": 1.0, "max_value": 100.0})
)

```

#### 2. Slovníkový vstup (vrací dict)

```python
from simplibs.randomize import bulk_randomizer

payload = bulk_randomizer({
    "user_id": int,
    "username": (str, {"min_length": 5}),
    "is_active": bool,
})
# -> {"user_id": 482, "username": "aX9qL", "is_active": True}

```

---

### Pohled pod pokličku: Vnitřní rozklad a zpracování Kwargs

> **Poznámka ke Kwargs:** Při předávání argumentů ve dvojici `(value_type, kwargs_mapping)` lze jako druhý prvek použít standardní Python `dict` (jehož klíče musí být řetězce `str` odpovídající parametrům generátoru) nebo doplňkovou třídu `Kwargs` z modulu `simplibs.randomize.tools`. Pro běžné použití je plně dostačující standardní slovník.

Níže je kompletní vnitřní kód funkce `bulk_randomizer` a jejích pomocných rutin `process_item` a `extract_type_and_kwargs`:

```python
def bulk_randomizer(
    *items: Any,
    get_randomizers: bool = False,
) -> Any:
    # 1. Detect dictionary input variant (single argument that is a dict)
    if len(items) == 1 and isinstance(items[0], dict):
        return {
            name: process_item(item, get_randomizers=get_randomizers)
            for name, item in items[0].items()
        }

    # 2. Standard positional tuple variant
    return tuple(
        process_item(item, get_randomizers=get_randomizers)
        for item in items
    )


def process_item(
    item: Any,
    *,
    get_randomizers: bool = False,
) -> Any:
    # 1. Normalize item into value_type and keyword arguments mapping
    value_type, kwargs = extract_type_and_kwargs(item)

    # 2. Return either resolved randomizer callable or execute randomized generation
    return (
        get_randomizer(value_type)
        if get_randomizers
        else randomize(value_type, **kwargs)
    )


def extract_type_and_kwargs(
    item: Any,
) -> tuple[Any, Mapping[str, Any]]:
    # 1. Detect kwargs tuple format: 2-element tuple where 2nd element is a Mapping
    if (
        isinstance(item, tuple)
        and len(item) == 2
        and isinstance(item[1], Mapping)
    ):

        # 1.1 Validate that all keys in the mapping are string parameter names
        if not all(isinstance(key, str) for key in item[1]):
            raise_not_all_keys_are_str(item)

        # 1.2 Return extracted type hint and keyword argument mapping
        return item[0], item[1]

    # 2. Return original item as value_type with an empty kwargs dictionary
    return item, {}

```

[▲ Zpět na obsah](https://www.google.com/search?q=%23-obsah-table-of-contents)
