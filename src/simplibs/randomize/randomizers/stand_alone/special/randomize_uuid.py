import uuid
# Inners
from ._validations.uuid import (
    validate_version_is_int,
    validate_version_is_supported,
)


def randomize_uuid(
    *,
    version: int = 4
) -> uuid.UUID:
    """
    Vygeneruje náhodné UUID.

    Parametry:
        version: verze UUID (podporována zejména 4 — náhodná).

    Návratová hodnota:
        Náhodné UUID.
    """

    # 1. Validations
    if not (
        type(version) is int
        and version == 4
    ):
        validate_version_is_int(version)
        validate_version_is_supported(version)

    # 2. Calculation
    return uuid.uuid4()