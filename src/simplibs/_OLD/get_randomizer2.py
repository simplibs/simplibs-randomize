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
) -> Any:


    # 1. Když není zadaná hodnota (vrací se None)
    if value_type is None:
        return None

    # 2. Když zadaná hodnota figuruje jako kíč (vrací se příslušný randomizer)
    if value_type in RANDOMIZERS.keys():
        return RANDOMIZERS[value_type]

    # 3. Když value má origin
    origin = get_origin(value_type)
    if origin is not None and origin in RANDOMIZERS.keys():
        return RANDOMIZERS[origin]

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
