from typing import Any, Literal

import pytest
from simplibs.randomize.exceptions import RandomizeError
from simplibs.randomize.randomizers.type_aware.structural import randomize_literal


def test_a_value_of_the_literal_is_returned() -> None:
    assert all(randomize_literal(Literal["apple", "banana", "cherry"]) in ("apple", "banana", "cherry") for _ in range(30))


def test_every_value_can_be_returned() -> None:
    assert {randomize_literal(Literal["a", "b", "c"]) for _ in range(200)} == {"a", "b", "c"}


def test_a_single_value_literal_always_gives_that_value() -> None:
    assert all(randomize_literal(Literal["only_one"]) == "only_one" for _ in range(10))


def test_values_of_mixed_types_keep_their_types() -> None:
    results = [randomize_literal(Literal["text", 42, True, None, b"x"]) for _ in range(300)]

    assert {(type(value), value) for value in results} == {(str, "text"), (int, 42), (bool, True), (type(None), None), (bytes, b"x")}


def test_a_nested_literal_is_flattened() -> None:
    assert {randomize_literal(Literal[Literal["a", "b"], "c"]) for _ in range(200)} == {"a", "b", "c"}


REFUSED = [
    (Literal, "RANDOMIZE_LITERAL_EMPTY_ERROR"),
    (Literal[()], "RANDOMIZE_LITERAL_EMPTY_ERROR"),
    (Any, "RANDOMIZE_TYPE_ORIGIN_ERROR"),
    (str, "RANDOMIZE_TYPE_ORIGIN_ERROR"),
    (["a"], "RANDOMIZE_TYPE_ORIGIN_ERROR"),
]
REFUSED_IDS = ["bare-literal", "empty-literal", "any", "str", "list"]


@pytest.mark.parametrize(("literal_type", "error_name"), REFUSED, ids=REFUSED_IDS)
def test_a_bad_argument_is_refused_and_a_bare_literal_does_not_give_none(literal_type: Any, error_name: str) -> None:
    with pytest.raises(RandomizeError) as caught:
        randomize_literal(literal_type)

    assert caught.value.error_name == error_name


def test_the_literal_type_is_a_required_argument() -> None:
    with pytest.raises(TypeError):
        randomize_literal()  # type: ignore[call-arg]
