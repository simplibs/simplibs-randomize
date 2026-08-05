from simplibs.exception import SimpleException
from simplibs.exception.testing import Kwargs

class RandomizeError(SimpleException):
    """
    Base exception class for all errors originating from the SimpleRandom library.
    """

    # Skip internal library frames when generating error location metadata.
    # This ensures that error messages point to user code rather than internal
    # implementation details, unless no user-level frames remain.
    _skip_locations = ("simplibs/random",)
