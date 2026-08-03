from typing import Any


class _BulkRandomizer:
    """Singleton pro hromadné generování náhodných hodnot nebo randomizérů."""

    def __call__(
        self,
        *items: Any,
        get_randomizers: bool = False,
    ) -> Any:
        """Hromadně vygeneruje náhodné hodnoty nebo dohledá randomizéry.

        Args:
            *items: Jedna nebo více položek...
            get_randomizers: Určuje, zda se mají vracet randomizéry...

        Returns:
            Tuple výsledků, nebo slovník výsledků.
        """
        if len(items) == 1 and isinstance(items[0], dict):
            return self._bulk_mapping(items[0], get_randomizers=get_randomizers)
        return self._bulk_sequence(items, get_randomizers=get_randomizers)

    @staticmethod
    def _normalize_spec(item: Any, /) -> tuple[Any, dict[str, Any]]:
        ...

    @staticmethod
    def _resolve_single(item: Any, /, *, get_randomizers: bool) -> Any:
        ...

    def _bulk_sequence(self, items: tuple[Any, ...], /, *, get_randomizers: bool) -> tuple[Any, ...]:
        ...

    def _bulk_mapping(self, items: dict[str, Any], /, *, get_randomizers: bool) -> dict[str, Any]:
        ...


bulk_randomizer = _BulkRandomizer()