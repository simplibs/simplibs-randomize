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
    Generates a random UUID.

    Parameters:
        version (int, optional):
            UUID version specification (currently supports version 4 - random).
            Defaults to 4.

    Returns:
        uuid.UUID:
            Random UUID object.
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


_DESIGN_NOTES = """
# randomize_uuid

## Conceptual Overview
- Type: `uuid.UUID` (Universally Unique Identifier).
- Purpose: Represents a 128-bit identifier designed to guarantee global 
  uniqueness across distributed systems without a central authority.
- Use Case: Used for primary keys in databases, session identifiers, 
  transaction IDs, and entity correlation tokens.

## Purpose & Architecture
`randomize_uuid` is a special stand-alone randomizer designed to produce 
standardized UUID instances, currently focused on randomly generated (Version 4) UUIDs.

## Design & Implementation Details
- Fast-path Validation: Ensures `version` is strictly an integer equal to `4`. 
  Delegates to specialized validation functions if the value or type fails to match.
- Generation Engine: Directly calls Python standard library `uuid.uuid4()`, 
  which generates a cryptographically pseudorandom UUID v4.
- Extensibility: Designed with a `version` parameter to allow future 
  support for other UUID versions (e.g., v1 or v7) if needed.

## Default Values & Edge Cases
- Default: `version = 4`.
- Version Constraint: Passing versions other than 4 will trigger boundary validation 
  failures (`validate_version_is_supported`).
"""