from typing import Literal, Union
from types import MappingProxyType, UnionType
from enum import Enum, EnumType, EnumMeta
# Inners
from .randomize_literal import randomize_literal
from .randomize_union import randomize_union
from .randomize_enum import randomize_enum


ALL_STRUCTURAL = MappingProxyType({
    Literal: randomize_literal,
    UnionType: randomize_union,
    Union: randomize_union,
    Enum: randomize_enum,
    EnumType: randomize_enum,
})
