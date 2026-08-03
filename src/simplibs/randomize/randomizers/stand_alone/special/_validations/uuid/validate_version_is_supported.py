# Outers
from ......exceptions import RandomizeError

SUPPORTED_UUID_VERSIONS: tuple[int, ...] = (4,)


def validate_version_is_supported(
    version: int
) -> None:
    """Validates that version is a supported UUID version."""

    if version in SUPPORTED_UUID_VERSIONS:
        return

    supported_str = ", ".join(map(str, SUPPORTED_UUID_VERSIONS))

    raise RandomizeError(
        error_name="UNSUPPORTED UUID VERSION",
        label="version",
        value=version,
        problem=f"UUID version {version} is not supported.",
        expected=f"A supported UUID version integer (currently: {supported_str}).",
        how_to_fix=(
            f"Pass a supported UUID version (e.g., version=4).",
        ),
        context="Validation of 'version' value in randomize_uuid().",
        exception=ValueError,
    )