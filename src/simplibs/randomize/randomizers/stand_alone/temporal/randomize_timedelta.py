import random
from datetime import timedelta
# Inners
from ._validations.timedelta import (
    validate_min_seconds_is_int,
    validate_max_seconds_is_int,
    validate_min_seconds_is_non_negative,
    validate_max_seconds_is_non_negative,
    validate_min_seconds_le_max_seconds,
)


def randomize_timedelta(
    *,
    min_seconds: int = 0,
    max_seconds: int = 60 * 60 * 24 * 30,
) -> timedelta:
    """
    Vygeneruje náhodný časový interval.

    Parametry:
        min_seconds: minimální délka intervalu v sekundách.
        max_seconds: maximální délka intervalu v sekundách (default 30 dní).

    Návratová hodnota:
        Náhodný timedelta mezi min_seconds a max_seconds.
    """

    # 1. Validations
    if not (
        type(min_seconds) is int
        and type(max_seconds) is int
        and min_seconds >= 0
        and max_seconds >= 0
        and min_seconds <= max_seconds
    ):
        validate_min_seconds_is_int(min_seconds)
        validate_max_seconds_is_int(max_seconds)
        validate_min_seconds_is_non_negative(min_seconds)
        validate_max_seconds_is_non_negative(max_seconds)
        validate_min_seconds_le_max_seconds(min_seconds, max_seconds)

    # 2. Calculation
    seconds = random.randint(min_seconds, max_seconds)
    return timedelta(seconds=seconds)