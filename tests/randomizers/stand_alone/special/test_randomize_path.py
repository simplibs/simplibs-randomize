import tempfile
from pathlib import Path
from typing import Any

import pytest
from simplibs.randomize.exceptions import RandomizeError
from simplibs.randomize.randomizers.stand_alone.special import randomize_path


def test_the_defaults_give_a_path_in_the_temporary_directory() -> None:
    result = randomize_path()

    assert isinstance(result, Path)
    assert result.parent == Path(tempfile.gettempdir())
    assert result.suffix == ".txt"
    assert len(result.stem) == 10


def test_no_directory_means_the_temporary_directory_of_the_system_at_the_moment_of_the_call(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(tempfile, "tempdir", str(tmp_path))

    assert randomize_path().parent == tmp_path


@pytest.mark.parametrize("directory", ["/var/log", Path("/var/log")], ids=["str", "path"])
def test_a_string_and_a_path_directory_give_the_same_parent(directory: Any) -> None:
    assert randomize_path(directory=directory).parent == Path("/var/log")


def test_the_name_has_the_requested_length_and_only_lowercase_letters() -> None:
    result = randomize_path(name_length=6, extension=".csv")

    assert len(result.stem) == 6
    assert result.stem.isalpha() and result.stem.islower() and result.stem.isascii()
    assert result.suffix == ".csv"


def test_a_double_extension_is_kept_whole() -> None:
    result = randomize_path(extension=".tar.gz", name_length=4)

    assert result.name.endswith(".tar.gz")
    assert len(result.name) == len(".tar.gz") + 4


def test_two_calls_give_different_names() -> None:
    assert len({randomize_path().name for _ in range(20)}) > 1


def test_nothing_is_created_on_the_disk(tmp_path: Path) -> None:
    result = randomize_path(directory=tmp_path)

    assert not result.exists()
    assert list(tmp_path.iterdir()) == []


REFUSED = [
    ({"directory": 123}, "RANDOMIZE_PARAM_TYPE_ERROR"),
    ({"extension": 123}, "RANDOMIZE_PARAM_TYPE_ERROR"),
    ({"name_length": "10"}, "RANDOMIZE_PARAM_TYPE_ERROR"),
    ({"name_length": True}, "RANDOMIZE_PARAM_TYPE_ERROR"),
    ({"extension": "txt"}, "RANDOMIZE_PATH_EXTENSION_ERROR"),
    ({"extension": ""}, "RANDOMIZE_PATH_EXTENSION_ERROR"),
    ({"name_length": 0}, "RANDOMIZE_PARAM_BOUNDS_ERROR"),
    ({"name_length": -3}, "RANDOMIZE_PARAM_BOUNDS_ERROR"),
]
REFUSED_IDS = ["directory-int", "extension-int", "name-length-str", "name-length-bool", "extension-no-dot", "extension-empty", "name-length-zero", "name-length-negative"]


@pytest.mark.parametrize(("kwargs", "error_name"), REFUSED, ids=REFUSED_IDS)
def test_a_bad_argument_is_refused_with_the_right_error_name(kwargs: dict[str, Any], error_name: str) -> None:
    with pytest.raises(RandomizeError) as caught:
        randomize_path(**kwargs)

    assert caught.value.error_name == error_name
