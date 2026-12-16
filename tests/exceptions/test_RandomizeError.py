from typing import Any

from simplibs.exception.testing import assert_exception_class
from simplibs.randomize.exceptions import RandomizeError


def test_randomize_error_contract(subtests: Any) -> None:
    assert_exception_class(
        subtests,
        RandomizeError,
        verbose=False,
        deep_check=True,
    )


def test_the_traceback_skips_the_frames_of_the_library() -> None:
    error = RandomizeError(message="X")

    assert "simplibs/random" in error.skip_locations


def test_the_text_contains_the_message_and_the_name_of_the_error() -> None:
    text = str(RandomizeError(message="Something failed"))

    assert "Something failed" in text
    assert "RandomizeError" in text or "RANDOMIZE ERROR" in text
