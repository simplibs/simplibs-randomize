from pathlib import Path, PurePosixPath
from typing import Any

import pytest
from simplibs.exception.testing import assert_exception_function
from simplibs.randomize.exceptions import RandomizeError
from simplibs.randomize.randomizers.stand_alone.special._validations.path import validate_directory_is_str_path_or_none


@pytest.mark.parametrize("directory", [123, b"/tmp", ["/tmp"], True], ids=["int", "bytes", "list", "bool"])
def test_validate_directory_is_str_path_or_none_contract(subtests: Any, directory: Any) -> None:
    exc = assert_exception_function(
        subtests,
        validate_directory_is_str_path_or_none,
        invalid_params=(directory,),
        valid_params=("/tmp",),
        exception_type=RandomizeError,
        error_name="RANDOMIZE_PARAM_TYPE_ERROR",
        label="directory",
        value=directory,
        problem=f"Expected str, Path or None, but received {type(directory).__name__}.",
        expected="A directory path as a string or Path instance, or None for the temporary directory of the system.",
        how_to_fix=(
            "Ensure you pass a string, a Path instance or None for directory.",
            "Example: randomize_path(directory='/var/log')",
        ),
        context="Validation of 'directory' parameter type in randomize_path().",
        exception=TypeError,
        verbose=False,
    )

    assert isinstance(exc, TypeError)


@pytest.mark.parametrize("directory", ["", "/tmp", Path("/tmp"), None], ids=["empty-str", "str", "path", "none"])
def test_a_string_a_path_and_none_are_accepted(directory: Any) -> None:
    validate_directory_is_str_path_or_none(directory)


def test_a_pure_path_is_not_accepted_as_it_is_not_a_path_instance() -> None:
    with pytest.raises(RandomizeError) as caught:
        validate_directory_is_str_path_or_none(PurePosixPath("/tmp"))

    assert caught.value.error_name == "RANDOMIZE_PARAM_TYPE_ERROR"
