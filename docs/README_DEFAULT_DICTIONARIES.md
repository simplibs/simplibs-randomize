# 📚 Dictionaries & Default Registries Overview

Tento dokument poskytuje kompletní přehled vnitřní struktury slovníků, které tvoří páteř vyhledávacího systému knihovny `simplibs.randomize`.

---

## 🧭 Obsah (Table of Contents)

- [1. Globální dispečer: `GLOBAL_RANDOMIZERS`](#1-globální-dispečer-global_randomizers)
- [2. Hlavní výchozí registry (`ALL_DEFAULT`)](#2-hlavní-výchozí-registry-all_default)
- [3. Meta-typy (`ALL_META_TYPES`)](#3-meta-typy-all_meta_types)
- [4. Samostatné randomizéry (`ALL_STAND_ALONE`)](#4-samostatné-randomizéry-all_stand_alone)
  - [Primitivní typy (`ALL_RPRIMITIVES`)](#primitivní-typy-all_rprimitives)
  - [Speciální typy (`ALL_SPECIAL`)](#speciální-typy-all_special)
  - [Časové a datumové typy (`ALL_TEMPORAL`)](#časové-a-datumové-typy-all_temporal)
- [5. Typově závislé randomizéry (`ALL_TYPE_AWARE`)](#5-typově-závislé-randomizéry-all_type_aware)
  - [Kolekce (`ALL_COLLECTIONS`)](#kolekce-all_collections)
  - [Strukturální typy (`ALL_STRUCTURAL`)](#strukturální-typy-all_structural)

---

## 1. Globální dispečer: `GLOBAL_RANDOMIZERS`

Celý systém vyhledávání generátorů stojí na standardní Python struktuře `ChainMap`. Ta umožňuje zřetězit více slovníků do jednoho virtuálního slovníku s přísnou prioritou vyhledávání od začátku do konce.

```python
GLOBAL_RANDOMIZERS = ChainMap(
    USER_RANDOMIZERS,
    SUBCLASSES_RANDOMIZERS,
    ALL_DEFAULT,
)

```

### Jak to funguje v praxi:

1. **Priorita uživatelských registrů:** Pokud máte v `USER_RANDOMIZERS` nebo `SUBCLASSES_RANDOMIZERS` zaregistrovaný vlastní generátor pro daný typ, `ChainMap` jej najde jako první a vrátí jej.
2. **Přeskakování (Fall-through):** Pokud klíč v uživatelských registrech neexistuje, `ChainMap` automaticky pokračuje na další v pořadí, až dorazí k výchozím systémovým hodnotám v `ALL_DEFAULT`.
3. **Živá aktuálnost:** `ChainMap` neprovede kopírování dat – odkazuje přímo na podkladové slovníky. Jakmile do uživatelského registru přidáte novou položku nebo ji smažete, `GLOBAL_RANDOMIZERS` je okamžitě aktuální bez nutnosti restartu či reinicializace.

[▲ Zpět na obsah](https://www.google.com/search?q=%23-obsah-table-of-contents)

---

## 2. Hlavní výchozí registry (`ALL_DEFAULT`)

Výchozí systémové registry jsou zabaleny do bezpečnostních objektů `MappingProxyType`, což znamená, že jsou **neměnné (read-only)** a nelze je za běhu programu nechtěně přepsat či poškodit.

```python
ALL_DEFAULT = MappingProxyType({
    **ALL_META_TYPES,
    **ALL_STAND_ALONE,
    **ALL_TYPE_AWARE,
})

```

[▲ Zpět na obsah](https://www.google.com/search?q=%23-obsah-table-of-contents)

---

## 3. Meta-typy (`ALL_META_TYPES`)

Zahrnuje generátory pro speciální meta-typy systému Python a hodnoty `None`.

```python
ALL_META_TYPES = MappingProxyType({
    Any: randomize_any,
    NoneType: get_none,
})

```

[▲ Zpět na obsah](https://www.google.com/search?q=%23-obsah-table-of-contents)

---

## 4. Samostatné randomizéry (`ALL_STAND_ALONE`)

Seskupuje všechny základní a speciální generátory, které nevyžadují složitou analýzu typových argumentů.

```python
ALL_STAND_ALONE = MappingProxyType({
    **ALL_RPRIMITIVES,
    **ALL_TEMPORAL,
    **ALL_SPECIAL,
})

```

### Primitivní typy (`ALL_RPRIMITIVES`)

Základní vestavěné datové typy jazyka Python a `Decimal`.

```python
ALL_RPRIMITIVES = MappingProxyType({
    bool: randomize_bool,
    int: randomize_int,
    float: randomize_float,
    str: randomize_str,
    bytes: randomize_bytes,
    Decimal: randomize_decimal,
})

```

### Speciální typy (`ALL_SPECIAL`)

Speciální systémové a objektové typy.

```python
ALL_SPECIAL = MappingProxyType({
    Path: randomize_path,
    UUID: randomize_uuid,
})

```

### Časové a datumové typy (`ALL_TEMPORAL`)

Práce s datem, časem a časovými intervaly.

```python
ALL_TEMPORAL = MappingProxyType({
    date: randomize_date,
    datetime: randomize_datetime,
    time: randomize_time,
    timedelta: randomize_timedelta,
})

```

[▲ Zpět na obsah](https://www.google.com/search?q=%23-obsah-table-of-contents)

---

## 5. Typově závislé randomizéry (`ALL_TYPE_AWARE`)

Registry pro generické typy a struktury, které vyžadují inspekci vnitřních typových nápověd (např. vnořené typy v kolekcích nebo varianty v unionech).

```python
ALL_TYPE_AWARE = MappingProxyType({
    **ALL_COLLECTIONS,
    **ALL_STRUCTURAL,
})

```

### Kolekce (`ALL_COLLECTIONS`)

Standardní kolekce jazyka Python podporující generické typování.

```python
ALL_COLLECTIONS = MappingProxyType({
    dict: randomize_dict,
    list: randomize_list,
    set: randomize_set,
    tuple: randomize_tuple,
})

```

### Strukturální typy (`ALL_STRUCTURAL`)

Registry pro pokročilé konstrukty typové kontroly.

```python
ALL_STRUCTURAL = MappingProxyType({
    Literal: randomize_literal,
    UnionType: randomize_union,
    Union: randomize_union,
    Enum: randomize_enum,
    EnumType: randomize_enum,
    EnumMeta: randomize_enum,
})

```

> **Poznámka k aliasům:** V sekci `ALL_STRUCTURAL` jsou záměrně použity různé varianty a interní reprezentace pro shodné koncepty (např. `Union` vs. moderní `UnionType`, nebo `Enum`, `EnumType` a `EnumMeta`). Tyto aliasy jsou zde proto, aby byl požadovaný prvek bezpečně zachytitelný bez ohledu na to, jakou verzi Pythonu používáte nebo jakým způsobem je typová nápověda definována.

[▲ Zpět na obsah](https://www.google.com/search?q=%23-obsah-table-of-contents)

