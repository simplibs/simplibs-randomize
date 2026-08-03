import random
from datetime import time
# Inners
from ._validations.time import (
    validate_min_hour_is_int,
    validate_max_hour_is_int,
    validate_min_hour_in_range,
    validate_max_hour_in_range,
    validate_min_hour_le_max_hour,
)


def randomize_time(
    *,
    min_hour: int = 0,
    max_hour: int = 23,
) -> time:
    """
    Vygeneruje náhodný čas (bez data).

    Parametry:
        min_hour: nejmenší možná hodina.
        max_hour: největší možná hodina.

    Návratová hodnota:
        Náhodný time s náhodnou hodinou, minutou a sekundou.
    """

    # 1. Validations
    if not (
        type(min_hour) is int
        and type(max_hour) is int
        and 0 <= min_hour <= 23
        and 0 <= max_hour <= 23
        and min_hour <= max_hour
    ):
        validate_min_hour_is_int(min_hour)
        validate_max_hour_is_int(max_hour)
        validate_min_hour_in_range(min_hour)
        validate_max_hour_in_range(max_hour)
        validate_min_hour_le_max_hour(min_hour, max_hour)

    # 2. Calculation
    hour = random.randint(min_hour, max_hour)
    minute = random.randint(0, 59)
    second = random.randint(0, 59)
    return time(hour=hour, minute=minute, second=second)