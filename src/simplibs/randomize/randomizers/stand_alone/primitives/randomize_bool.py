import random
# Inners
from ._validations.bool import (
    validate_true_probability_is_float,
    validate_true_probability_in_range
)


def randomize_bool(
    *,
    true_probability: float = 0.5
) -> bool:
    """
    Vygeneruje náhodnou boolean hodnotu.

    Parametry:
        true_probability: pravděpodobnost, že výsledek bude True (0.0–1.0).

    Návratová hodnota:
        Náhodné True/False.
    """

    # 1. Validations
    if not (
        type(true_probability) is float
        and 0.0 <= true_probability <= 1.0
    ):
        validate_true_probability_is_float(true_probability)
        validate_true_probability_in_range(true_probability)

    # 2. Calculation
    return random.random() < true_probability
