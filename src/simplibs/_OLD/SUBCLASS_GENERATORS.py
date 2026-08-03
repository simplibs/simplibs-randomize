from enum import Enum

# structural
from .structural.randomize_enum import randomize_enum

SUBCLASS_GENERATORS = {
    Enum: randomize_enum,
}