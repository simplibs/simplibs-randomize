import pytest
import uuid
from simplibs.randomize.randomizers.stand_alone.special.randomize_uuid import randomize_uuid


def test_randomize_uuid_default():
    """Verifies default behavior returns a valid UUID object of version 4."""
    result = randomize_uuid()
    assert isinstance(result, uuid.UUID)
    assert result.version == 4