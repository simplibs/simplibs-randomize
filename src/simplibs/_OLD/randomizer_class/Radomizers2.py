from dataclasses import dataclass
from typing import Any, Callable
Generator = Callable[..., Any]


from .meta_types import ALL_META_TYPES
from .direct_types.primitives import ALL_RPRIMITIVES
from .direct_types.temporal import ALL_TEMPORAL
from .direct_types.special import ALL_SPECIAL
from .origin_types.collections import ALL_COLLECTIONS
from .origin_types.structural import ALL_STRUCTURAL


class Radomizers:

    # Meta types
    _META_TYPES = ALL_META_TYPES

    # Stand alone
    _RPRIMITIVES = ALL_RPRIMITIVES
    _TEMPORAL= ALL_TEMPORAL
    _SPECIAL = ALL_SPECIAL

    # Type aware
    _COLLECTIONS = ALL_COLLECTIONS
    _STRUCTURAL = ALL_STRUCTURAL

    # Users
    _USERS: dict[Any, Callable] = {}

    # All
    _ALL: dict[Any, Callable] = {}

    @classmethod
    def refresh_all(cls):
        _ALL = {
            **cls._META_TYPES,
            **cls._RPRIMITIVES,
            **cls._TEMPORAL,
            **cls._SPECIAL,
            **cls._COLLECTIONS,
            **cls._STRUCTURAL,
            **cls._USERS
        }

    @classmethod
    def add(
        cls,
        value_type: Any,
        randomizer: Generator,
    ) -> None:
        """
        Register a generator for a value type.

        Args:
            value_type: Value type to register.
            randomizer: Generator callable.
        """
        validate_value_type_can_be_key()
        validate_randomizer_is_callable()
        cls._RANDOMIZERS[value_type] = randomizer

    @classmethod
    def remove(
        cls,
        value_type: Any,
        *,
        raise_if_none
    ) -> Any:
        if not value_type in cls._RANDOMIZERS:
            if not raise_if_none:
                return
            raise "Nenalezen"
        cls._RANDOMIZERS.pop(value_type)

    @classmethod
    def reset(cls) -> None:
        # Možná přejmenovat na clear
        cls._RANDOMIZERS = {}

    @classmethod
    def has_key(
        cls,
        value_type: Any,
        *,
        users_olny: bool = False,
        build_only: bool = False
    ) -> bool:
        if users_olny and build_only:
            raise "Neplatné zadání"
        if not build_only and value_type in cls._RANDOMIZERS:
            return True
        if users_olny:
            return False
        all_keys = ALL_RANDOMIZERS.keys()
        return value_type in all_keys

    @classmethod
    def keys(
        cls,
        *,
        users_olny: bool = False,
        build_only: bool = False
    ) -> Any:
        if users_olny and build_only:
            raise "Neplatné zadání"
        if users_olny:
            return cls._RANDOMIZERS.keys()
        if build_only:
            return ALL_RANDOMIZERS.keys()
        return ALL_RANDOMIZERS.keys() + cls._RANDOMIZERS.keys()

    @classmethod
    def has_randomizer(
        cls,
        value_type: Any,
        *,
        users_olny: bool = False,
        build_only: bool = False
    ) -> bool:
        if users_olny and build_only:
            raise "Neplatné zadání"
        if not build_only and value_type in cls._RANDOMIZERS:
            return True
        if users_olny:
            return False
        all_keys = ALL_RANDOMIZERS.keys()
        return value_type in all_keys