import random
from datetime import datetime, timedelta
# Inners
from ._validations.datetime import (
    validate_start_is_datetime,
    validate_end_is_datetime,
    validate_start_le_end,
)


def randomize_datetime(
    *,
    start: datetime = datetime(2020, 1, 1),
    end: datetime = datetime(2025, 12, 31),
) -> datetime:
    """
    Vygeneruje náhodný datetime v daném rozsahu.

    Parametry:
        start: nejstarší možný okamžik (včetně).
        end: nejnovější možný okamžik (včetně).

    Návratová hodnota:
        Náhodný datetime z intervalu [start, end].
    """

    # 1. Validations
    if not (
        type(start) is datetime
        and type(end) is datetime
        and start <= end
    ):
        validate_start_is_datetime(start)
        validate_end_is_datetime(end)
        validate_start_le_end(start, end)

    # 2. Calculation
    total_seconds = int((end - start).total_seconds())
    return start + timedelta(seconds=random.randint(0, total_seconds))