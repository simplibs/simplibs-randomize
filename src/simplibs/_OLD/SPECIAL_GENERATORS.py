from typing import Literal
from types import UnionType


# structural
from .structural.randomize_literal import randomize_literal
from .structural.randomize_union import randomize_union



SPECIAL_GENERATORS = {
    Literal: randomize_literal,
    UnionType: randomize_union,
}