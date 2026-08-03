from ..randomizers.stand_alone.STAND_ALONE_GENERATORS import STAND_ALONE_GENERATORS
from ..randomizers.type_aware.SUBCLASS_GENERATORS import SUBCLASS_GENERATORS
from ..randomizers.type_aware.SPECIAL_GENERATORS import SPECIAL_GENERATORS
from ..randomizers.type_aware.TYPE_ORIGIN_GENERATORS import TYPE_ORIGIN_GENERATORS

def get_all_keys():
    return (
        *STAND_ALONE_GENERATORS.keys(),
        *SUBCLASS_GENERATORS.keys(),
        *SPECIAL_GENERATORS.keys(),
        *TYPE_ORIGIN_GENERATORS.keys()
    )


def get_randomizer(value_type):

    # 1. stand alone
    if value_type in STAND_ALONE_GENERATORS:
        return STAND_ALONE_GENERATORS[value_type]


    # 2. origin based
    origin = get_origin(value_type)

    if origin in TYPE_ORIGIN_GENERATORS:
        return TYPE_ORIGIN_GENERATORS[origin]


    # 3. special
    if origin in SPECIAL_GENERATORS:
        return SPECIAL_GENERATORS[origin]


    # 4. subclass
    if isinstance(value_type, type):
        for base, generator in SUBCLASS_GENERATORS.items():
            if issubclass(value_type, base):
                return generator


    raise ValueError(...)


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