import pytest
# Tested file
from simplibs.randomize.randomizers._validations._get_value_type_example import (
    _get_value_type_example
)


@pytest.mark.parametrize(
    "type_name, expected_output",
    [
        ("dict", "dict[str, int], "),
        ("list", "list[str], "),
        ("set", "set[str], "),
        ("tuple", "tuple[str, ...], "),
        ("str", ""),
        ("bytes", ""),
        ("unknown", ""),
        ("", ""),
    ],
)
def test_get_value_type_example(type_name: str, expected_output: str) -> None:
    result = _get_value_type_example(type_name)
    assert result == expected_output