import random
# Inners
from ._validations.bytes import (
    validate_min_length_is_int,
    validate_max_length_is_int,
    validate_min_length_is_non_negative,
    validate_max_length_is_non_negative,
    validate_min_length_le_max_length,
)


def randomize_bytes(
    *,
    min_length: int = 5,
    max_length: int = 15
) -> bytes:
    """
    Vygeneruje náhodnou sekvenci bytů.

    Parametry:
        min_length: minimální délka v bytech.
        max_length: maximální délka v bytech.

    Návratová hodnota:
        Náhodný bytes objekt o délce mezi min_length a max_length.
    """

    # 1. Validations
    if not (
        type(min_length) is int
        and type(max_length) is int
        and min_length >= 0
        and max_length >= 0
        and min_length <= max_length
    ):
        validate_min_length_is_int(min_length)
        validate_max_length_is_int(max_length)
        validate_min_length_is_non_negative(min_length)
        validate_max_length_is_non_negative(max_length)
        validate_min_length_le_max_length(min_length, max_length)

    # 2. Calculation
    length = random.randint(min_length, max_length)
    return random.randbytes(length)