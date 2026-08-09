from simplibs.exception import SimpleException

class RandomizeError(SimpleException):
    """Base exception class for all errors originating from the SimpleRandom library."""

    # Skip internal library frames when generating error location metadata.
    # This ensures that error messages point to user code rather than internal
    # implementation details, unless no user-level frames remain.
    _skip_locations = ("simplibs/random",)


_DESIGN_NOTES = """
# RandomizeError Base Exception

## Conceptual Overview
- Type: Base Library Exception Class.
- Purpose: Serves as the root exception for all errors raised by the SimpleRandom library, 
  inheriting from `simplibs.exception.SimpleException`.
- Role in Architecture: Enables robust catch-all error handling (`except RandomizeError:`) for consumers, 
  capturing any failure originating from randomizer resolution, validation, or execution.

## Purpose & Architecture
- By establishing a unified exception hierarchy rooted in `RandomizeError`, users can easily intercept 
  any library-specific fault without needing to catch built-in or unrelated errors.
- Dynamic inheritance (via `SimpleException`) injects native Python exceptions (such as `KeyError`) 
  into the error's MRO, allowing code to catch either `RandomizeError` or the underlying native exception seamlessly.

## Design & Implementation Details
- **Traceback Frame Filtering (`_skip_locations`):** Configures the underlying `SimpleException` metadata 
  mechanism to automatically skip internal frames matching `"simplibs/random"`. 
- This points debugging locations directly to consumer-written code rather than internal library machinery, 
  while ensuring that the last internal frame is preserved if no user frames remain.
"""