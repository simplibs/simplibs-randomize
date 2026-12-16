from enum import Enum
from typing import Annotated, Any, Literal, Optional

import pytest
from simplibs.randomize import randomize
from simplibs.randomize.exceptions import RandomizeError
from simplibs.randomize.registry import RANDOMIZERS, LocalRegistry


class Color(Enum):
    RED = 1
    GREEN = 2


class Unregistered:
    pass


def test_none_gives_none() -> None:
    assert randomize(None) is None


def test_the_default_call_gives_none() -> None:
    assert randomize() is None


@pytest.mark.parametrize(
    ("value_type", "expected_type"),
    [(int, int), (str, str), (float, float), (bool, bool), (bytes, bytes), (Color, Color)],
    ids=["int", "str", "float", "bool", "bytes", "enum"],
)
def test_a_simple_type_gives_a_value_of_that_type(value_type: Any, expected_type: type) -> None:
    assert type(randomize(value_type)) is expected_type


def test_kwargs_are_passed_to_the_randomizer() -> None:
    assert all(5 <= randomize(int, min_value=5, max_value=7) <= 7 for _ in range(50))


def test_explicit_kwargs_win_over_the_automatic_type_injection() -> None:
    result = randomize(list[int], list_type=list[str], min_length=1, max_length=1)

    assert type(result[0]) is str


NESTED = [
    (list[list[int]], lambda value: all(type(item) is list and all(type(x) is int for x in item) for item in value)),
    (dict[str, list[int]], lambda value: all(type(k) is str and type(v) is list and all(type(x) is int for x in v) for k, v in value.items())),
    (Optional[list[int]], lambda value: value is None or all(type(x) is int for x in value)),
    (list[Color], lambda value: all(type(item) is Color for item in value)),
    (list[Literal["a", "b"]], lambda value: all(item in ("a", "b") for item in value)),
    (tuple[int, str], lambda value: type(value[0]) is int and type(value[1]) is str),
    (tuple[()], lambda value: value == ()),
]
NESTED_IDS = ["list-of-lists", "dict-of-lists", "optional-list", "list-of-enum", "list-of-literal", "fixed-tuple", "empty-tuple"]


@pytest.mark.parametrize(("value_type", "check"), NESTED, ids=NESTED_IDS)
def test_nested_types_keep_their_arguments(value_type: Any, check: Any) -> None:
    for _ in range(20):
        assert check(randomize(value_type))


@pytest.mark.parametrize(
    ("value_type", "expected_type"),
    [(Annotated[int, "meta"], int), (Annotated[Annotated[str, "a"], "b"], str), (Annotated[list[int], "meta"], list), (Annotated[tuple[int, str], "meta"], tuple)],
    ids=["simple", "nested", "generic", "fixed-tuple"],
)
def test_annotated_is_generated_as_the_wrapped_type(value_type: Any, expected_type: type) -> None:
    assert type(randomize(value_type)) is expected_type


def test_annotated_inside_a_collection_is_generated_as_the_wrapped_type() -> None:
    result = randomize(list[Annotated[int, "meta"]], min_length=3, max_length=3)

    assert len(result) == 3
    assert all(type(item) is int for item in result)


def test_annotated_none_gives_none() -> None:
    assert randomize(Annotated[None, "meta"]) is None


def test_a_user_randomizer_is_used() -> None:
    RANDOMIZERS[Unregistered] = lambda *_: "custom"

    assert randomize(Unregistered) == "custom"


def test_a_local_registry_reaches_nested_types() -> None:
    with LocalRegistry() as registry:
        registry[Color] = lambda *_: Color.GREEN

        assert randomize(list[Color], min_length=2, max_length=2) == [Color.GREEN, Color.GREEN]
        assert randomize(dict[str, Color], min_length=1, max_length=1).popitem()[1] is Color.GREEN


def test_a_type_without_a_randomizer_is_refused() -> None:
    with pytest.raises(RandomizeError) as caught:
        randomize(Unregistered)

    assert caught.value.error_name == "RANDOMIZE_RESOLVE_NOT_FOUND_ERROR"


def test_a_randomize_error_of_the_randomizer_passes_through_unchanged() -> None:
    with pytest.raises(RandomizeError) as caught:
        randomize(int, min_value="a")

    assert caught.value.error_name == "RANDOMIZE_PARAM_TYPE_ERROR"


def test_an_unexpected_error_of_the_randomizer_is_wrapped() -> None:
    def broken(**_: Any) -> None:
        raise ZeroDivisionError("boom")

    RANDOMIZERS[Unregistered] = broken

    with pytest.raises(RandomizeError) as caught:
        randomize(Unregistered)

    assert caught.value.error_name == "RANDOMIZE_RESOLVE_EXECUTION_FAILED_ERROR"
    assert isinstance(caught.value.__cause__ or caught.value.__context__, ZeroDivisionError)


def test_an_unknown_keyword_is_reported_as_an_execution_failure_with_the_signature() -> None:
    with pytest.raises(RandomizeError) as caught:
        randomize(int, nonsense=1)

    assert caught.value.error_name == "RANDOMIZE_RESOLVE_EXECUTION_FAILED_ERROR"
    assert "Accepted signature: randomize_int(" in str(caught.value)
