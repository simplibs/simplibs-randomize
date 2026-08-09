import pytest
import uuid
from simplibs.randomize.randomizers.stand_alone.special.randomize_uuid import randomize_uuid
from simplibs.randomize.exceptions.RandomizeError import RandomizeError


def test_randomize_uuid_default():
    """Verifies default behavior returns a valid UUID object of version 4."""
    result = randomize_uuid()
    assert isinstance(result, uuid.UUID)
    assert result.version == 4


def test_randomize_uuid_invalid_types_raises_error():
    """Verifies that non-integer version types raise unified RandomizeError."""
    with pytest.raises(RandomizeError) as exc_info:
        randomize_uuid(version="4")  # type: ignore

    assert isinstance(exc_info.value, RandomizeError)


def test_randomize_uuid_unsupported_version_raises_error():
    """Verifies that unsupported UUID versions raise unified RandomizeError."""
    with pytest.raises(RandomizeError) as exc_info:
        randomize_uuid(version=1)

    assert isinstance(exc_info.value, RandomizeError)