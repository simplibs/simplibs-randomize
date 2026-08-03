import random
import string
from pathlib import Path
# Inners
from ._validations.path import (
    validate_directory_is_str_or_path,
    validate_extension_is_str,
    validate_extension_starts_with_dot,
    validate_name_length_is_int,
    validate_name_length_is_positive,
)


def randomize_path(
    *,
    directory: str = "/tmp",
    extension: str = ".txt",
    name_length: int = 10,
) -> Path:
    """
    Vygeneruje náhodnou cestu k souboru (soubor nemusí reálně existovat).

    Parametry:
        directory: adresář, ve kterém má cesta "ležet".
        extension: přípona souboru (včetně tečky).
        name_length: délka náhodně generovaného jména souboru.

    Návratová hodnota:
        Path složená z directory/nahodne_jmeno + extension.
    """

    # 1. Validations
    if not (
        (type(directory) is str or isinstance(directory, Path))
        and type(extension) is str
        and extension.startswith(".")
        and type(name_length) is int
        and name_length > 0
    ):
        validate_directory_is_str_or_path(directory)
        validate_extension_is_str(extension)
        validate_extension_starts_with_dot(extension)
        validate_name_length_is_int(name_length)
        validate_name_length_is_positive(name_length)

    # 2. Calculation
    name = "".join(random.choices(string.ascii_lowercase, k=name_length))
    return Path(directory) / f"{name}{extension}"