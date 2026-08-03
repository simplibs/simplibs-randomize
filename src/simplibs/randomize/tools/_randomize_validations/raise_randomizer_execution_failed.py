from typing import Any, Callable
# Outers
from ...exceptions import RandomizeError


def raise_randomizer_execution_failed(
    value_type: Any,
    randomizer: Callable[..., Any],
    kwargs: dict[str, Any],
    original_exception: Exception,
) -> None:
    """Vyvolá výjimku oznamující, že při vykonávání randomizéru došlo k chybě.

    Pokud je předaná výjimka již typu RandomizeError, re-raisene ji přímo
    bez jakéhokoliv přebalování.
    """
    # 1. Pokud jde o naši doménovou výjimku, jednoduše ji propustíme dál
    if isinstance(original_exception, RandomizeError):
        raise original_exception

    # 2. Neočekávané chyby obalíme do strukturované výjimky
    rand_name = getattr(randomizer, "__name__", str(randomizer))
    type_name = getattr(value_type, "__name__", str(value_type))

    raise RandomizeError(
        error_name="RANDOMIZER_EXECUTION_FAILED",
        exception=original_exception,
        label="value_type",
        value=value_type,
        problem=(
            "An unexpected error occurred during randomizer execution.",
            f"Function '{rand_name}' failed to generate a value.",
        ),
        expected="Successful execution of the randomizer callable.",
        context=(
            f"Target type: {type_name}",
            f"Executed randomizer: {rand_name}()",
            f"Passed kwargs: {kwargs}",
        ),
        how_to_fix=(
            f"Check the internal logic inside '{rand_name}()'.",
            "Verify that passed keyword arguments match the function signature.",
            "Inspect the underlying intercepted exception below for details.",
        ),
    )