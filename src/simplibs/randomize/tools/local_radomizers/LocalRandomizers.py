from typing import Any, Callable
# Outers
from ...dictionaries.base_class import RandomizerBase
# Inners
from ._helpers import get_random_value as _get_random_value
from ._helpers import get_randomizer as _get_randomizer
from ._helpers import process_bulk


class LocalRandomizers(RandomizerBase):
    """Lokální registr generátorů náhodných hodnot s možností přebíjení globálních pravidel.

    Umožňuje registraci vlastních randomizérů a jejich vyhledávání v lokálním
    kontextu. Pokud randomizér není nalezen lokálně, automaticky propadne (fallback)
    do vyhledávání v globálním registru.
    """

    def get_randomizer(
        self,
        value_type: Any,
    ) -> Callable[..., Any] | None:
        """Dohledá generátor náhodných hodnot (randomizér) pro zadaný datový typ.

        Vyhledávání probíhá po jednotlivých prioritách nejprve v lokálním registru
        a následně v registrům globálním (přímý klíč -> origin generik -> typ hodnoty -> subclass).

        Args:
            value_type: Datový typ nebo hodnota, pro kterou se má najít randomizér
                (např. int, str, list[int], nebo vlastní třída).

        Returns:
            Volatelná funkce (Callable) randomizéru, nebo None, pokud randomizér
            nebyl v lokálním ani globálním registru nalezen (případně pokud byl
            value_type rovněž None).
        """
        return _get_randomizer(self, value_type)

    def get_random_value(
        self,
        value_type: Any,
        **kwargs: Any,
    ) -> Any:
        """Vygeneruje a vrátí náhodnou hodnotu pro zadaný datový typ.

        Nejprve dohledá příslušný randomizér (lokálně s propadem do globálu)
        a následně jej zavolá s předanými argumenty.

        Args:
            value_type: Datový typ, podle kterého se určuje způsob generování
                náhodné hodnoty.
            **kwargs: Dodatečné volitelné parametry předávané přímo získanému
                randomizéru (např. min_value, max_value, length atd.).

        Returns:
            Vygenerovaná náhodná hodnota daného typu, nebo None, pokud byl
            value_type rovněž None.

        Raises:
            RandomizeError: Vyvolána v případě, že pro daný typ nebyl nalezen
                žádný randomizér, nebo selhalo samotné generování hodnoty.
        """
        return _get_random_value(self, value_type, **kwargs)

    def bulk_get_random_value(
        self,
        *items: Any,
    ) -> Any:
        """Hromadně vygeneruje náhodné hodnoty pro více zadaných datových typů.

        Akceptuje buď seznam pozicionálních argumentů, nebo jediný slovník.
        Jednotlivé položky mohou být přímo typy (např. int) nebo dvojice
        tuple(typ, kwargs_dict).

        Args:
            *items: Jedna nebo více položek k vygenerování.
                - Pozicionální varianta: bulk_get_random_value(int, (str, {"min_length": 5}))
                - Slovníková varianta: bulk_get_random_value({"age": int, "code": str})

        Returns:
            N-tice (tuple) vygenerovaných hodnot u pozicionální varianty,
            nebo slovník (dict) vygenerovaných hodnot se zachovanými klíči
            u slovníkové varianty.
        """
        return process_bulk(items, method=self.get_random_value, pass_kwargs=True)

    def bulk_get_randomizer(
        self,
        *items: Any,
    ) -> Any:
        """Hromadně dohledá randomizéry pro více zadaných datových typů.

        Funguje analogicky jako bulk_get_random_value, ale namísto generování
        výsledných hodnot vrací samotné funkce randomizérů (Callable).

        Args:
            *items: Jedna nebo více položek k dohledání (typy nebo n-tice s kwargs).
                Případné kwargs v definicích položek jsou při hledání ignorovány.

        Returns:
            N-tice (tuple) dohledaných randomizérů (Callable | None), nebo
            slovník (dict) dohledaných randomizérů u slovníkové varianty.
        """
        return process_bulk(items, method=self.get_randomizer, pass_kwargs=False)