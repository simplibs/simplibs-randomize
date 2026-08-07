import random
# Outers
from ..._common_validations import (
    validate_min_length_is_int,
    validate_max_length_is_int,
    validate_min_length_is_non_negative,
    validate_max_length_is_non_negative,
    validate_min_length_le_max_length,
)


def randomize_bytes(
    *,
    min_length: int = 5,
    max_length: int = 15
) -> bytes:
    """
    Generates a random sequence of bytes.

    Parameters:
        min_length (int, optional):
            Minimum length in bytes.
            Defaults to 5.
        max_length (int, optional):
            Maximum length in bytes.
            Defaults to 15.

    Returns:
        bytes:
            Random bytes object with a length between min_length and max_length.
    """

    # 1. Validations
    if not (
        type(min_length) is int
        and type(max_length) is int
        and min_length >= 0
        and max_length >= 0
        and min_length <= max_length
    ):
        validate_min_length_is_int(min_length, "bytes")
        validate_max_length_is_int(max_length, "bytes")
        validate_min_length_is_non_negative(min_length, "bytes")
        validate_max_length_is_non_negative(max_length, "bytes")
        validate_min_length_le_max_length(min_length, max_length, "bytes")

    # 2. Calculation
    length = random.randint(min_length, max_length)
    return random.randbytes(length)


_DESIGN_NOTES = """
# randomize_bytes

## Conceptual Overview
- Type: `bytes` (Byte sequence).
- Purpose: Represents raw binary data (immutable sequence 
  of integers in the range `0–255`).
- Use Case: Used for network protocols, cryptography, 
  binary file handling, hashing tests, and stream buffer 
  mocking.

## Purpose & Architecture
`randomize_bytes` is a stand-alone randomizer designed 
to generate immutable binary payloads with dynamic, 
bounded lengths.

## Design & Implementation Details
- Fast-path Validation: Performs quick type and bound 
  checks (`type is int`, non-negative, `min <= max`). 
  Delegates to specialized functions only when 
  a boundary condition is violated.
- Generation Engine: Leverages `random.randbytes(length)` 
  from standard library after resolving a discrete length 
  via `random.randint()`.

## Default Values & Edge Cases
- Default: `min_length = 5`, `max_length = 15`.
- Zero Length (`min_length = 0`, `max_length = 0`): 
  Returns an empty `b""` payload.
- Equal Bounds (`min_length == max_length`): 
  Produces a payload of fixed size.
"""