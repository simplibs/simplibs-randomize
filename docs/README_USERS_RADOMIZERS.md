# 🛠️ Custom Registries & Global Extension Reference

Tento dokument vysvětluje, jak rozšířit knihovnu `simplibs.randomize` o vlastní generátory nebo jak přetížit (override) výchozí chování systému pomocí dvou globálních uživatelských registrů:

1. **`USER_RANDOMIZERS`**: Pro přesné typové shody a přímé klíče (vysoká priorita vyhledávání).
2. **`SUBCLASSES_RANDOMIZERS`**: Pro typy vyžadující kontroly dědičnosti (`issubclass` / MRO lookup).

---

## 🧭 Obsah (Table of Contents)

- [1. Přetěžování a rozšiřování registrů](#1-přetěžování-a-rozšiřování-registrů)
- [2. Přehled registrů a exportovaných funkcí](#2-přehled-registrů-a-exportovaných-funkcí)
  - [Registr přesných shod: `USER_RANDOMIZERS`](#registr-přesných-shod-user_randomizers)
  - [Registr dědičnosti: `SUBCLASSES_RANDOMIZERS`](#registr-dědičnosti-subclasses_randomizers)
- [3. Příklady použití v praxi](#3-příklady-použití-v-praxi)
  - [Přepsání výchozího generátoru pro `str`](#přepsání-výchozího-generátoru-pro-str)
  - [Přidání podpory pro vlastní třídu skrze dědičnost](#přidání-podpory-pro-vlastní-třídu-skrze-dědičnost)
- [4. Pohled pod pokličku: Vnitřní třídy](#4-pohled-pod-pokličku-vnitřní-třídy)
  - [Základní třída `RandomizerBase`](#základní-třída-randomizerbase)
  - [Specializovaná třída `SubclassRandomizers`](#specializovaná-třída-subclassrandomizers)

---

## 1. Přetěžování a rozšiřování registrů

Knihovna `simplibs-randomize` vyhledává generátory podle přísně definované hierarchie. Uživatelské registry **mají vždy přednost před vestavěnými výchozími generátory** (`ALL_DEFAULT_RANDOMIZERS`).

Díky tomu můžete:
* **Přetížit výchozí chování**: Například změnit formátování všech generovaných řetězců `str` nebo rozsah čísel `int` napříč celou aplikací.
* **Přidat vlastní doménové typy**: Registrovat generátory pro vaše vlastní Pydantic modely, ORM entity nebo custom datové třídy.

[▲ Zpět na obsah](#-obsah-table-of-contents)

---

## 2. Přehled registrů a exportovaných funkcí

Knihovna poskytuje dvě singleton instance registrů a z nich přímo exportované funkce pro pohodlnou práci bez nutnosti importovat samotné objekty registrů.

---

### Registr přesných shod: `USER_RANDOMIZERS`

Slouží k registraci generátorů, které se vyhledávají pomocí přesné shody klíče (případně skrze origin generických typů).

| Exportovaná funkce | Ekvivalentní volání na instanci | Popis |
| :--- | :--- | :--- |
| `add_randomizer(key, func)` | `USER_RANDOMIZERS.add(key, func)` | Přidá jeden generátor pod zadaný typ/klíč. |
| `add_randomizers(mapping)` | `USER_RANDOMIZERS.add_many(mapping)` | Přidá více generátorů ze slovníku. |
| `remove_randomizer(key)` | `USER_RANDOMIZERS.remove(key)` | Odstraní generátor podle klíče a vrátí jej. |
| `remove_randomizers(keys)` | `USER_RANDOMIZERS.remove_many(keys)` | Hromadně odstraní seznam klíčů. |
| `remove_all_randomizers()` | `USER_RANDOMIZERS.remove_all()` | Kompletně vyčistí celý registr. |

#### Vnitřní provázání funkcí s singletonem:
```python
USER_RANDOMIZERS = RandomizerBase()

add_randomizer = USER_RANDOMIZERS.add
add_randomizers = USER_RANDOMIZERS.add_many
remove_randomizer = USER_RANDOMIZERS.remove
remove_randomizers = USER_RANDOMIZERS.remove_many
remove_all_randomizers = USER_RANDOMIZERS.remove_all

```

[▲ Zpět na obsah](https://www.google.com/search?q=%23-obsah-table-of-contents)

---

### Registr dědičnosti: `SUBCLASSES_RANDOMIZERS`

Slouží pro registraci generátorů vázaných na objektové hierarchie. Klíčem **musí být platná třída (type)**. Vyhledávání probíhá pomocí `issubclass(value_type, registered_base_class)`.

| Exportovaná funkce | Ekvivalentní volání na instanci | Popis |
| --- | --- | --- |
| `add_subclass_randomizer(key, func)` | `SUBCLASSES_RANDOMIZERS.add(key, func)` | Přidá generátor pro rodinu tříd (bázovou třídu). |
| `add_subclass_randomizers(mapping)` | `SUBCLASSES_RANDOMIZERS.add_many(mapping)` | Hromadně přidá více podtřídních generátorů. |
| `remove_subclass_randomizer(key)` | `SUBCLASSES_RANDOMIZERS.remove(key)` | Odstraní registraci pro bázovou třídu. |
| `remove_subclass_randomizers(keys)` | `SUBCLASSES_RANDOMIZERS.remove_many(keys)` | Hromadně odstraní bázové třídy podle klíčů. |
| `remove_all_subclass_randomizers()` | `SUBCLASSES_RANDOMIZERS.remove_all()` | Kompletně vyčistí registr dědičnosti. |
| `search_subclass_randomizer(type)` | `SUBCLASSES_RANDOMIZERS.search(type)` | Vyhledá generátor pro typ podle dědičnosti. |

#### Vnitřní provázání funkcí s singletonem:

```python
SUBCLASSES_RANDOMIZERS = SubclassRandomizers()

add_subclass_randomizer = SUBCLASSES_RANDOMIZERS.add
add_subclass_randomizers = SUBCLASSES_RANDOMIZERS.add_many
remove_subclass_randomizer = SUBCLASSES_RANDOMIZERS.remove
remove_subclass_randomizers = SUBCLASSES_RANDOMIZERS.remove_many
remove_all_subclass_randomizers = SUBCLASSES_RANDOMIZERS.remove_all
search_subclass_randomizer = SUBCLASSES_RANDOMIZERS.search

```

[▲ Zpět na obsah](https://www.google.com/search?q=%23-obsah-table-of-contents)

---

## 3. Příklady použití v praxi

Všechny funkce i objekty registrů lze importovat přímo z hlavního balíčku `simplibs.randomize`.

### Přepsání výchozího generátoru pro `str`

```python
from simplibs.randomize import add_randomizer, randomize, remove_randomizer

# Registrace vlastního generátoru pro typ str
add_randomizer(str, lambda: "CUSTOM_GLOBAL_STRING")

# randomize() nyní přednostně použije uživatelské pravidlo
print(randomize(str)) # -> "CUSTOM_GLOBAL_STRING"

# Úklid registrace
remove_randomizer(str)

```

---

### Přidání podpory pro vlastní třídu skrze dědičnost

```python
from simplibs.randomize import add_subclass_randomizer, randomize

class BaseEntity:
    pass

class UserEntity(BaseEntity):
    def __init__(self, name: str):
        self.name = name

# Registrujeme generátor pro bázovou třídu BaseEntity
add_subclass_randomizer(BaseEntity, lambda: UserEntity(name="GeneratedUser"))

# randomize() vyhledá generátor i pro potomka UserEntity
user = randomize(UserEntity)
print(user.name) # -> "GeneratedUser"

```

[▲ Zpět na obsah](https://www.google.com/search?q=%23-obsah-table-of-contents)

---

## 4. Pohled pod pokličku: Vnitřní třídy

Pro lepší pochopení architektury a možností registrů nahlédněte do zdrojové implementace základních tříd registrů.

Obe registry fungují jako validované dict-like struktury (dědí z `MutableMapping`), což znamená, že s nimi můžete pracovat buď pomocí explicitních metod (`add`, `remove`), nebo standardní slovníkovou syntaxí (`USER_RANDOMIZERS[str] = my_func`).

### Základní třída `RandomizerBase`

```python
K = TypeVar("K")
V = TypeVar("V", bound=Callable[..., Any])


class RandomizerBase(MutableMapping[K, V]):
    """Validated custom dictionary for randomizer registration."""

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        self._randomizers: dict[K, V] = {}
        self.update(*args, **kwargs)

    # Mandatory Dunders for MutableMapping
    def __getitem__(self, key: K) -> V:
        return self._randomizers[key]

    def __setitem__(self, key: K, value: V) -> None:
        if key is None or not callable(value):
            validate_key_is_none(key)
            validate_value_is_not_callable(key, value)

        self._randomizers[key] = value

    def __delitem__(self, key: K) -> None:
        del self._randomizers[key]

    def __iter__(self) -> Iterator[K]:
        return iter(self._randomizers)

    def __len__(self) -> int:
        return len(self._randomizers)

    def __repr__(self) -> str:
        return f"{type(self).__name__}({self._randomizers!r})"

    # Explicit Public Helper Interface
    def add(self, key: K, value: V) -> None:
        """Adds a new randomizer to the registry (bracket notation alias)."""
        self[key] = value

    def add_many(self, mapping: Mapping[K, V]) -> None:
        """Adds multiple randomizers at once from a mapping."""
        self.update(mapping)

    def remove(self, key: K) -> V | None:
        """Removes a key from the registry and returns its randomizer."""
        return self.pop(key, None)

    def remove_many(self, keys: Iterable[K]) -> None:
        """Removes multiple keys from the registry in batch."""
        for key in keys:
            self.pop(key, None)

    def remove_all(self) -> None:
        """Removes all registered entries, clearing the registry."""
        self._randomizers.clear()

```

---

### Specializovaná třída `SubclassRandomizers`

`SubclassRandomizers` rozšiřuje `RandomizerBase` o striktní kontrolu, že vložený klíč je Python třída (`isinstance(key, type)`), a přidává algoritmus pro vyhledávání podle dědičnosti.

```python
K = TypeVar("K", bound=type)  # Key MUST be a class (type)
V = TypeVar("V", bound=Callable[..., Any])


class SubclassRandomizers(RandomizerBase[K, V]):
    """Specialized registry for randomizers bound to class inheritance hierarchies."""

    def __setitem__(self, key: K, value: V) -> None:
        super().__setitem__(key, value)
        if not isinstance(key, type):
            raise_subclass_key_is_not_a_type(key)

    def search(self, value_type: Any) -> V | None:
        """Finds a matching randomizer based on class inheritance (issubclass)."""
        if not isinstance(value_type, type):
            return None

        for base_type, randomizer in self.items():
            if issubclass(value_type, base_type):
                return randomizer

        return None

```

[▲ Zpět na obsah](https://www.google.com/search?q=%23-obsah-table-of-contents)
