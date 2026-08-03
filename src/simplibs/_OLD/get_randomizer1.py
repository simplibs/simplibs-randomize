from typing import Any, get_origin
# Outers
from ..exceptions import RandomizeError
from ..randomizers.meta_types.get_none import get_none
from ..randomizers.ALL_RANDOMIZERS import ALL_RANDOMIZERS
from ..randomizers.CLASS_TYPES import CLASS_TYPES
from ..randomizers.structural.randomize_union import randomize_union
from ..randomizers.structural.randomize_literal import randomize_literal
from ..users_radomizers.USER_RADOOMIZERS import USER_RADOOMIZERS
from ..users_radomizers.Radomizers import RANDOMIZERS

def get_randomizer(
    value_type: Any = None,
    *,
    accept_none: bool = True,
    raise_unknown: bool = True,
    _build_only: bool = False
) -> Any:

    # if value_type in USER_RADOOMIZERS.keys(build_only=_build_only)

    # 0. NoneType (speciální případ)
    if value_type is None or value_type is type(None) and not accept_none:
        get_none()
        # nebo vyvolat výjimku (doporučeno)
        ...

    # # 1. Přímé klíče (ALL_RANDOMIZER_KEYS)
    #    → primitives, temporal, special, Any, NoneType (pokud povolíme)
    # if value_type in ALL_RANDOMIZERS.keys():
    #     return ALL_RANDOMIZERS[value_type]
    if value_type in RANDOMIZERS.keys():
        return RANDOMIZERS[value_type]


    # 2. Origin-based typy
    #    → dict, list, set, tuple, Literal, UnionType, typing.Dict, typing.List, ...
    origin = get_origin(value_type)
    if origin in ALL_RANDOMIZERS.keys():
        return ALL_RANDOMIZERS[origin]

    # 3. Subclass-based typy
    #    → Enum, PathLike, atd.
    if isinstance(value_type, type):
        for base_type, generator in CLASS_TYPES.items():
            if issubclass(value_type, base_type):
                return generator

    # 4. Speciální typy, které se nedají chytit přes origin
    #    → UnionType vs typing.Union
    #    → Literal vs typing.Literal
    #    → případně další
    if is_union(value_type):
        return randomize_union

    if is_literal(value_type):
        return randomize_literal
    #
    # # 5. Fallback pro Any
    # if value_type is Any:
    #     return randomize_any

    # 6. Pokud nic nefungovalo → výjimka
    raise RandomizeError(
        error_name="UNSUPPORTED TYPE",
        label="value_type",
        value=value_type,
        problem="No randomizer found for the given type.",
        expected="A supported type or a type with a known origin.",
        how_to_fix=(
            "Ensure that the type is supported by SimpleRandom.",
            "If it is a custom type, register a custom randomizer.",
        ),
        context="Resolution of randomizer in get_randomizer().",
        exception=TypeError,
    )

"""
Zjistit zda dělat i isninstance 
- na které typy se to vyplatí 
- a zda pro namísto procházení CLASS_TYPES jen validovat Enum:
"""

# def get_randomizer(
#     value_type: Any,
# ) -> Generator:
#     """
#     Resolve a generator for a value type.
#
#     Args:
#         value_type: Requested value type.
#
#     Returns:
#         Matching generator.
#
#     Raises:
#         ValueError: If no generator can be resolved.
#     """
#
#     if value_type in GENERATORS:
#         return GENERATORS[value_type]
#
#     if isinstance(value_type, UnionType):
#         return resolve_union(value_type)
#
#     if isinstance(value_type, type):
#         if issubclass(value_type, Enum):
#             return resolve_enum(value_type)
#
#     origin = getattr(value_type, "__origin__", None)
#
#     resolver = _ORIGIN_RESOLVERS.get(origin)
#     if resolver is not None:
#         return resolver(value_type)
#
#     raise ValueError(
#         f"No generator registered for {value_type!r}."
#     )