from typing import Any, Callable
Generator = Callable[..., Any]


from .tools.get_randomizer import get_randomizer, get_all_keys
from .tools.randomize import randomize
from .users_radomizers.Radomizers import Radomizers

class SimpleRandom(Radomizers):
    """
    Registry of random value generators.
    """

    @classmethod
    def get_randomizer(
        cls,
        value_type: Any,
    ) -> Generator:
        """
        Return a generator for a value type.

        Args:
            value_type: Requested value type.

        Returns:
            Matching generator.
        """
        if value_type in cls._RANDOMIZERS:
            return cls._RANDOMIZERS[value_type]
        return get_randomizer(value_type)

    @classmethod
    def get_random_value(
        cls,
        value_type: Any,
    ) -> Any:
        if value_type in cls._RANDOMIZERS:
            try:
                return cls._RANDOMIZERS[value_type]()
            except Exception:
                raise "Chyba při výpočtu - asi chybý parametry"
        return randomize(value_type)

    @classmethod
    def bulk_random_value(
        cls,
        value_types: Any,
    ) -> Any:
        values = []
        for value_type in value_types:
            if value_type in cls._RANDOMIZERS:
                try:
                    values.append(cls._RANDOMIZERS[value_type]())
                except Exception:
                    raise "Chyba při výpočtu - asi chybý parametry"
            values.append(randomize(value_type))

    @classmethod
    def bulk_random_value_dict(
        cls,
        value_types: list[Generator] | tuple[Generator, ...],
        value_names: list[str] | tuple[str, ...]
    ) -> Any:
        values = cls.bulk_random_value(value_types)
        if not len(value_types) == len(value_names):
            raise "nesedí počet generátorů a jmen"
        return dict(zip(value_names, values))

