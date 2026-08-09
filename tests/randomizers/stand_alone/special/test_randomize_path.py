import pytest
from pathlib import Path
from simplibs.randomize.randomizers.stand_alone.special.randomize_path import randomize_path
from simplibs.randomize.exceptions.RandomizeError import RandomizeError


def test_randomize_path_default():
    """Verifies default behavior returns a Path object with default directory, extension, and length."""
    result = randomize_path()
    assert isinstance(result, Path)
    assert result.parent == Path("/tmp")
    assert result.suffix == ".txt"
    assert len(result.stem) == 10


def test_randomize_path_custom_inputs():
    """Verifies successful path generation with a custom Path/str directory, extension, and name length."""
    custom_dir = Path("/var/log")
    result = randomize_path(directory=custom_dir, extension=".tar.gz", name_length=6)

    assert isinstance(result, Path)
    assert result.parent == custom_dir
    assert result.suffix == ".gz"  # path.suffix gets the final extension part, or check name suffix
    assert result.name.endswith(".tar.gz")
    assert len(result.name[: -len(".tar.gz")]) == 6


def test_randomize_path_invalid_types_raises_error():
    """Verifies that invalid types for directory, extension, or name_length raise unified RandomizeError."""
    with pytest.raises(RandomizeError) as exc_info:
        randomize_path(directory=123)  # type: ignore

    assert isinstance(exc_info.value, RandomizeError)

    with pytest.raises(RandomizeError) as exc_info:
        randomize_path(extension=123)  # type: ignore

    assert isinstance(exc_info.value, RandomizeError)

    with pytest.raises(RandomizeError) as exc_info:
        randomize_path(name_length="10")  # type: ignore

    assert isinstance(exc_info.value, RandomizeError)


def test_randomize_path_invalid_constraints_raises_error():
    """Verifies that extensions lacking a leading dot or non-positive name lengths raise unified RandomizeError."""
    # extension missing leading dot
    with pytest.raises(RandomizeError) as exc_info:
        randomize_path(extension="txt")

    assert isinstance(exc_info.value, RandomizeError)

    # non-positive name length (must be > 0)
    with pytest.raises(RandomizeError) as exc_info:
        randomize_path(name_length=0)

    assert isinstance(exc_info.value, RandomizeError)