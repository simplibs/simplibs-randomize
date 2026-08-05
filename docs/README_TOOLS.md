# 🧰 Tools & Helper Utilities

Tento dokument představuje užitečné nástroje a pomocné utility, které knihovna `simplibs.randomize` nabízí. Můžete je používat v kombinaci s generátory pro zjednodušení práce, případně zcela samostatně.

---

## 🧭 Obsah (Table of Contents)

- [1. Dekorátor pro automatické předání typu: `value_type_name`](#1-dekorátor-pro-automatické-předání-typu-value_type_name)
  - [Smysl a použití](#smysl-a-použití)
  - [Pohled pod pokličku: Implementace `value_type_name`](#pohled-pod-pokličku-implementace-value_type_name)
- [2. Sémantický obal pro argumenty: `Kwargs`](#2-sémantický-obal-pro-argumenty-kwargs)
  - [Smysl a použití](#smysl-a-použití-1)
  - [Pohled pod pokličku: Implementace `Kwargs`](#pohled-pod-pokličku-implementace-kwargs)

---

## 1. Dekorátor pro automatické předání typu: `value_type_name`

### Smysl a použití
Při psaní vlastních custom randomizérů občas potřebujete, aby generátor věděl, pro jaký konkrétní typ (nebo vnořený datový typ) byl právě spuštěn (typicky u kolekcí, uniantních typů nebo obecných generátorů).

Namísto toho, aby uživatel musel tuto informaci složitě předávat přes `kwargs`, slouží dekorátor `value_type_name`. Označí konkrétní parametr funkce a vyhledávací mechanismus (`randomize()`) do něj **automaticky injektuje cílový typ** (jako řetězec nebo objekt podle kontextu).

### Pohled pod pokličku: Implementace `value_type_name`

```python
def value_type_name(param_name: str) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """Decorator marking a function parameter to receive the target value type automatically."""

    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:

        # 1. Input validation
        if not isinstance(param_name, str):
            raise_param_name_is_not_str(param_name, func)

        # 2. Attach parameter metadata attribute
        func._value_type_name = param_name

        # 3. Return the modified callable
        return func

    return decorator

```

[▲ Zpět na obsah](https://www.google.com/search?q=%23-obsah-table-of-contents)

---

## 2. Sémantický obal pro argumenty: `Kwargs`

### Smysl a použití

Třída `Kwargs` (reexportovaná z pomocné knihovny `simple-exception`) slouží jako explicitní sémantický obal, který jednoznačně **odlišuje keyword argumenty od standardních pozičních mapovacích hodnot**.

Pro samotné fungování knihovny není nezbytně nutná, ale oceníte ji v situacích, kdy provádíte **hromadné generování dat (bulk operace)** a chcete jednoznačně odlišit běžný slovník hodnot od konfiguračních parametrů (`kwargs`) určených pro konkrétní generátor. Zabraňuje to typové ambidextrii uvnitř normalizační pipeline.

### Pohled pod pokličku: Implementace `Kwargs`

```python
@dataclass(slots=True, frozen=True, init=False)
class Kwargs(Mapping[str, Any]):
    """Explicit semantic wrapper distinguishing keyword arguments from positional dict values."""

    _values: dict[str, Any]

    def __init__(
        self,
        *args: Mapping[str, Any],
        **kwargs: Any
    ) -> None:
        """Initialize the keyword argument storage layer."""
        if args and (len(args) > 1 or not isinstance(args[0], Mapping)):
            raise_unsupported_kwargs_parameter(self, args)

        base = dict(args[0]) if args else {}
        base.update(kwargs)
        object.__setattr__(self, "_values", base)

    def __iter__(self) -> Iterator[str]:
        return iter(self._values)

    def __len__(self) -> int:
        return len(self._values)

    def __getitem__(self, key: str) -> Any:
        return self._values[key]

    def __repr__(self) -> str:
        return f"{type(self).__name__}({self._values!r})"

```

[▲ Zpět na obsah](https://www.google.com/search?q=%23-obsah-table-of-contents)
