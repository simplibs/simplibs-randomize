import uuid
import pytest

# Target
from src.simplibs.randomize.randomizers.stand_alone.special.randomize_uuid import (
    randomize_uuid
)


def test_randomize_uuid_default_version():
    """
    Defaultní verze je 4 → musí se vygenerovat UUIDv4.
    """
    result = randomize_uuid()
    assert isinstance(result, uuid.UUID)
    assert result.version == 4


def test_randomize_uuid_version_4_explicit():
    """
    Pokud je version=4 explicitně → stále UUIDv4.
    """
    result = randomize_uuid(version=4)
    assert isinstance(result, uuid.UUID)
    assert result.version == 4


def test_randomize_uuid_invalid_version_type():
    """
    version musí být int → jiný typ vyvolá validační chybu.
    """
    with pytest.raises(Exception):
        randomize_uuid(version="4")


def test_randomize_uuid_invalid_version_not_supported():
    """
    Podporována je pouze verze 4 → jiná verze vyvolá validační chybu.
    """
    with pytest.raises(Exception):
        randomize_uuid(version=1)


def test_randomize_uuid_random_behavior_is_consistent():
    """
    Mock uuid.uuid4 → deterministické chování.
    """
    original_uuid4 = uuid.uuid4

    try:
        # uuid4 vrátí vždy stejný UUID
        fixed = uuid.UUID("00000000-0000-4000-8000-000000000000")
        uuid.uuid4 = lambda: fixed

        result = randomize_uuid()
        assert result == fixed
        assert result.version == 4

    finally:
        uuid.uuid4 = original_uuid4
