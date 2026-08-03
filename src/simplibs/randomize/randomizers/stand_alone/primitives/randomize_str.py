import random
import string
# Inners
from ._validations.str import (
    validate_min_length_is_int,
    validate_max_length_is_int,
    validate_min_length_is_non_negative,
    validate_max_length_is_non_negative,
    validate_min_length_le_max_length,
    validate_alphabet_is_str,
    validate_alphabet_is_not_empty,
)


def randomize_str(
    *,
    min_length: int = 5,
    max_length: int = 15,
    alphabet: str = string.ascii_letters + string.digits,
) -> str:
    """
    Vygeneruje náhodný textový řetězec.

    Parametry:
        min_length: minimální délka řetězce.
        max_length: maximální délka řetězce.
        alphabet: množina znaků, ze kterých se řetězec skládá.

    Návratová hodnota:
        Náhodný str o délce mezi min_length a max_length.
    """

    # 1. Validations
    if not (
        type(min_length) is int
        and type(max_length) is int
        and type(alphabet) is str
        and min_length >= 0
        and max_length >= 0
        and min_length <= max_length
        and len(alphabet) > 0
    ):
        validate_min_length_is_int(min_length)
        validate_max_length_is_int(max_length)
        validate_min_length_is_non_negative(min_length)
        validate_max_length_is_non_negative(max_length)
        validate_min_length_le_max_length(min_length, max_length)
        validate_alphabet_is_str(alphabet)
        validate_alphabet_is_not_empty(alphabet)

    # 2. Calculation
    length = random.randint(min_length, max_length)
    return "".join(random.choices(alphabet, k=length))