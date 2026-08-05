# 🔒 Local Contexts & Isolated Overrides (`LocalRandomizers`)

Tento dokument detailně popisuje třídu **`LocalRandomizers`**, která slouží k vytvoření plně izolovaných kontextových registrů. Umožňuje definovat vlastní pravidla a přetěžovat generátory pouze pro konkrétní část kódu nebo testovací případ, aniž by se tyto změny jakkoliv propisovaly do globálního stavu aplikace.

---

## 🧭 Obsah (Table of Contents)

- [1. Smysl a účel lokálních registrů](#1-smysl-a-účel-lokálních-registrů)
- [2. Aktualizovaná hierarchie vyhledávání](#2-aktualizovaná-hierarchie-vyhledávání)
- [3. Chování MutableMapping a validace klíčů](#3-chování-mutablemapping-a-validace-klíčů)
- [4. Kompletní přehled metod třídy `LocalRandomizers`](#4-kompletní-přehled-metod-třídy-localrandomizers)
  - [Metody pro správu lokálního registru (deděno)](#metody-pro-správu-lokálního-registru-deděno)
  - [Metody pro vyhledávání a generování hodnot](#metody-pro-vyhledávání-a-generování-hodnot)
- [5. Příklad použití v praxi](#5-příklad-použití-v-praxi)

---

## 1. Smysl a účel lokálních registrů

Při psaní robustních unit testů nebo specifických exekučních logik se často objevuje požadavek dočasně změnit chování generování dat (např. vynutit, aby se pro konkrétní test generovaly specifické hodnoty řetězců nebo mockované objekty).

Úprava globálních slovníků (`USER_RANDOMIZERS`) by ovlivnila celou aplikaci a mohla by vést k nekonzistencím v paralelně běžících testech. Třída `LocalRandomizers` tento problém řeší:
* **Izolace:** Každá instance vytvoří vlastní lokální úložiště, které je zcela oddělené od ostatních.
* **Automatický fallback:** Pokud lokální registr neobsahuje pravidlo pro požadovaný typ, systém se automaticky a bezpečně dotáže globálních registrů.
* **Čistota testů:** Po skončení testu a zániku instance lokálního registru nezůstanou v aplikaci žádné globální vedlejší účinky.

[▲ Zpět na obsah](#-obsah-table-of-contents)

---

## 2. Aktualizovaná hierarchie vyhledávání

S použitím instance `LocalRandomizers` se celá vyhledávací pipeline rozšiřuje o nejvyšší prioritu – lokální registr dané instance se prohledává jako vůbec první v pořadí:


```

┌────────────────────────────────────────────────────────┐
│ 0. Local Instance Registry (LocalRandomizers instance) │
└───────────────────────────┬────────────────────────────┘
│ (if not found)
▼
┌────────────────────────────────────────────────────────┐
│ 1. USER_RANDOMIZERS (Explicit exact-type mapping)      │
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

[▲ Zpět na obsah](#-obsah-table-of-contents)

---

## 3. Chování MutableMapping a validace klíčů

Třída `LocalRandomizers` dědí ze základní třídy `RandomizerBase`, což znamená, že **plně implementuje rozhraní `MutableMapping`**. Můžete s ní pracovat jako s běžným slovníkem Pythonu (podporuje bracket notaci `local_reg[int] = func`, iteraci, operátor `in`, mazání atd.).

Při vkládání nových položek (`__setitem__`) probíhá automatická validace:
1. **Klíč nesmí být `None`** (vyvolá odpovídající výjimku).
2. **Hodnota musí být volatelný objekt** (callable / funkce).

[▲ Zpět na obsah](#-obsah-table-of-contents)

---

## 4. Kompletní přehled metod třídy `LocalRandomizers`

Následující tabulka a přehled popisují všechny metody, kterými instance `LocalRandomizers` disponuje.

### Metody pro správu lokálního registru (deděno z `RandomizerBase`)

Tyto metody slouží k přidávání a odebírání lokálních pravidel:

* **`add(key, value)`**: Přidá nový lokální randomizér (alias pro bracket notaci `self[key] = value`).
* **`add_many(mapping)`**: Hromadně přidá více randomizérů z poskytnutého slovníku nebo mapování.
* **`remove(key)`**: Odstraní specifikovaný klíč z lokálního registru a vrátí odstraněný generátor (nebo `None`, pokud klíč neexistoval).
* **`remove_many(keys)`**: Hromadně odstraní seznam klíčů z lokálního registru (neexistující klíče tiše přeskakuje).
* **`remove_all()`**: Kompletně vymaže všechny položky z lokálního registru.

---

### Metody pro vyhledávání a generování hodnot

```python
    def get_randomizer(
        self,
        value_type: Any,
    ) -> Callable[..., Any] | None:
        """Finds a randomizer generator callable for the specified data type hint.

        Lookup follows a prioritized pipeline checking the local instance registry first,
        followed by global registries (exact key -> generic origin -> value type -> subclass).
        """
        return _get_randomizer(self, value_type)


    def get_random_value(
        self,
        value_type: Any,
        **kwargs: Any,
    ) -> Any:
        """Generates and returns a random value based on the specified target data type.

        Resolves the appropriate randomizer callable (checking local overrides first with global fallbacks)
        and executes it with any passed keyword arguments.
        """
        return _get_random_value(self, value_type, **kwargs)


    def bulk_get_random_value(
        self,
        *items: Any,
    ) -> Any:
        """Bulk generates random values for multiple target data type specifications.

        Accepts either a series of positional arguments or a single dictionary mapping.
        Individual item specifications can be standalone type hints (e.g., int) or 2-tuples
        of (value_type, kwargs_dict).
        """
        return process_bulk(items, method=self.get_random_value, pass_kwargs=True)


    def bulk_get_randomizer(
        self,
        *items: Any,
    ) -> Any:
        """Bulk resolves randomizer generator callables for multiple target data type specifications.

        Operates analogously to bulk_get_random_value, but returns the raw generator callables (Callable)
        instead of executing value randomization.
        """
        return process_bulk(items, method=self.get_randomizer, pass_kwargs=False)

```

[▲ Zpět na obsah](https://www.google.com/search?q=%23-obsah-table-of-contents)

---

## 5. Příklad použití v praxi

Následující ukázka demonstruje použití `LocalRandomizers` v testovacím prostředí:

```python
from simplibs.randomize import LocalRandomizers

# Vytvoření izolovaného lokálního kontextu
local_ctx = LocalRandomizers()

# Definice lokálního přepsání pro typ str
local_ctx.add(str, lambda: "MOCK_LOCAL_VALUE")

# 1. Pro typ str se použije lokální pravidlo
val_str = local_ctx.get_random_value(str)
print(val_str) # -> "MOCK_LOCAL_VALUE"

# 2. Pro typ int (který není lokálně definován) se automaticky použijí globální registry
val_int = local_ctx.get_random_value(int, min_value=1, max_value=10)
print(val_int) # -> náhodné číslo mezi 1 a 10

# 3. Hromadné generování přes lokální kontext
data = local_ctx.bulk_get_random_value({
    "id": int,
    "name": str,
})
print(data) # -> {"id": 482, "name": "MOCK_LOCAL_VALUE"}

```

[▲ Zpět na obsah](https://www.google.com/search?q=%23-obsah-table-of-contents)
