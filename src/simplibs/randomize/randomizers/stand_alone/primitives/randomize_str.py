import random
import string
# Outers
from ..._common_validations import (
    validate_min_length_is_int,
    validate_max_length_is_int,
    validate_min_length_is_non_negative,
    validate_max_length_is_non_negative,
    validate_min_length_le_max_length,
)
# Inners
from ._validations.str import (
    validate_alphabet_is_str,
    validate_alphabet_is_not_empty,
)


def randomize_str(
    *,
    min_length: int = 5,
    max_length: int = 15,
    alphabet: str = string.ascii_letters + string.digits,
) -> str:
    """
    Generates a random text string.

    Parameters:
        min_length (int, optional):
            Minimum string length.
            Defaults to 5.
        max_length (int, optional):
            Maximum string length.
            Defaults to 15.
        alphabet (str, optional):
            Set of characters used to build the string.
            Defaults to ascii_letters + digits.

    Returns:
        str:
            Random string with length between min_length and max_length.
    """

    # 1. Validations
    if not (
        type(min_length) is int
        and type(max_length) is int
        and type(alphabet) is str
        and min_length >= 0
        and max_length >= 0
        and min_length <= max_length
        and len(alphabet) > 0
    ):
        validate_min_length_is_int(min_length, "str")
        validate_max_length_is_int(max_length, "str")
        validate_min_length_is_non_negative(min_length, "str")
        validate_max_length_is_non_negative(max_length, "str")
        validate_min_length_le_max_length(min_length, max_length, "str")
        validate_alphabet_is_str(alphabet)
        validate_alphabet_is_not_empty(alphabet)

    # 2. Calculation
    length = random.randint(min_length, max_length)
    return "".join(random.choices(alphabet, k=length))


_DESIGN_NOTES = """
# randomize_str

## Conceptual Overview
- Type: `str` (Text string / Character sequence).
- Purpose: Represents immutable text sequences consisting of Unicode characters.
- Use Case: Used for mock user names, passwords, tokens, descriptive text, 
  identifiers, and arbitrary string property generation.

## Purpose & Architecture
`randomize_str` is a stand-alone randomizer designed to assemble 
random text strings using a configurable character set (alphabet) 
and variable length bounds.

## Design & Implementation Details
- Fast-path Validation: Verifies that lengths are non-negative integers 
  satisfying `min <= max`, and that `alphabet` is a non-empty string. 
  Bypasses validation function calls unless a boundary fails.
- Assembly Engine: Selects string length via `random.randint()`, draws 
  `k` uniform selections with replacement using `random.choices(alphabet, k=length)`, 
  and joins them into a single string.

## Default Values & Edge Cases
- Default: `min_length = 5`, `max_length = 15`, 
  `alphabet = ascii_letters + digits`.
- Empty Output (`min_length = 0`, `max_length = 0`): Yields `""`.
- Custom Alphabet: Supports restricted character pools (e.g., `"0123456789ABCDEF"` 
  for hex strings).
"""