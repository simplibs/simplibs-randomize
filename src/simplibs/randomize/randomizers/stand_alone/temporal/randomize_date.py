import random
from datetime import date, timedelta
# Inners
from ._validations.date import (
    validate_start_is_date,
    validate_end_is_date,
    validate_start_le_end,
)


def randomize_date(
    *,
    start: date = date(2020, 1, 1),
    end: date = date(2025, 12, 31),
) -> date:
    """
    Vygeneruje náhodné datum v daném rozsahu.

    Parametry:
        start: nejstarší možné datum (včetně).
        end: nejnovější možné datum (včetně).

    Návratová hodnota:
        Náhodné date z intervalu [start, end].
    """

    # 1. Validations
    if not (
        type(start) is date
        and type(end) is date
        and start <= end
    ):
        validate_start_is_date(start)
        validate_end_is_date(end)
        validate_start_le_end(start, end)

    # 2. Calculation
    delta = end - start
    return start + timedelta(days=random.randint(0, delta.days))