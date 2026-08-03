from dataclasses import dataclass
from typing import Any, Callable
Generator = Callable[..., Any]


from .ALL_DEFAULT import ALL_DEFAULT


class Radomizers:
    """
    add()

    remove()

    get()

    clear()

    contains()

    keys()

    items()
    """

    _randomizers: dict[Any, Callable] = {}

    @classmethod
    def add(
        cls,
        value_type: Any,
        randomizer: Generator,
        *,
        replace=False
    ) -> None:
        """
        Register a generator for a value type.

        Args:
            value_type: Value type to register.
            randomizer: Generator callable.
        """
        validate_value_type_can_be_key()
        validate_randomizer_is_callable()
        cls._USERS[value_type] = randomizer
        cls.refresh_all()

    @classmethod
    def remove(
        cls,
        value_type: Any,
        *,
        ignore_missing=False
    ) -> Any:
        if not value_type in cls._USERS:
            if not ignore_missing:
                return
            raise "Nenalezen"
        cls._USERS.pop(value_type)
        cls.refresh_all()

    @classmethod
    def clear(cls) -> None:
        # Možná přejmenovat na clear
        cls._USERS = {}
        cls.refresh_all()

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