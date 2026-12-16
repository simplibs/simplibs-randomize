from enum import Enum
from typing import Any, Optional, Union

import pytest
from simplibs.randomize.exceptions import RandomizeError
from simplibs.randomize.randomizers.type_aware.structural import randomize_union
from simplibs.randomize.registry import RANDOMIZERS, LocalRegistry


class Color(Enum):
    RED = 1
    GREEN = 2


class CustomA:
    pass


class CustomB:
    pass


class NoRandomizer:
    pass


def test_every_variant_of_a_union_can_be_generated() -> None:
    RANDOMIZERS[CustomA] = lambda *_: "from_a"
    RANDOMIZERS[CustomB] = lambda *_: "from_b"

    assert {randomize_union(Union[CustomA, CustomB]) for _ in range(100)} == {"from_a", "from_b"}


@pytest.mark.parametrize("union_type", [int | str, Union[int, str]], ids=["pipe", "typing"])
def test_both_spellings_of_a_union_work(union_type: Any) -> None:
    results = [randomize_union(union_type) for _ in range(100)]

    assert {type(result) for result in results} == {int, str}


def test_the_variants_of_a_union_keep_their_arguments() -> None:
    results = [randomize_union(list[int] | dict[str, int]) for _ in range(100)]

    assert {type(result) for result in results} == {list, dict}
    assert all(all(type(item) is int for item in result) for result in results if type(result) is list)
    assert all(all(type(value) is int for value in result.values()) for result in results if type(result) is dict)


def test_an_enum_variant_gives_a_member() -> None:
    assert {randomize_union(Color | str) for _ in range(100)} >= {Color.RED, Color.GREEN}


def test_a_local_registry_reaches_the_variants() -> None:
    with LocalRegistry() as registry:
        registry[Color] = lambda *_: Color.GREEN

        assert {randomize_union(Color | None, none_probability=0.0) for _ in range(20)} == {Color.GREEN}


def test_none_probability_one_always_gives_none() -> None:
    assert all(randomize_union(Optional[int], none_probability=1.0) is None for _ in range(30))
    assert all(randomize_union(Optional[int], none_probability=1) is None for _ in range(30))


def test_none_probability_zero_never_gives_none() -> None:
    assert all(type(randomize_union(Optional[int], none_probability=0.0)) is int for _ in range(100))
    assert all(type(randomize_union(Optional[int], none_probability=0)) is int for _ in range(100))


def test_the_default_none_probability_gives_both_none_and_values() -> None:
    results = [randomize_union(Optional[int]) for _ in range(300)]
    none_share = results.count(None) / len(results)

    assert 0.15 < none_share < 0.45


def test_a_union_without_none_ignores_none_probability() -> None:
    assert all(randomize_union(int | str, none_probability=1.0) is not None for _ in range(30))


def test_a_variant_without_a_randomizer_is_refused_even_when_it_would_not_be_drawn() -> None:
    with pytest.raises(RandomizeError) as caught:
        randomize_union(int | NoRandomizer, none_probability=0.0)

    assert caught.value.error_name == "RANDOMIZE_RESOLVE_NOT_FOUND_ERROR"


REFUSED = [
    ((Union,), {}, "RANDOMIZE_UNION_EMPTY_ERROR"),
    ((Any,), {}, "RANDOMIZE_TYPE_ORIGIN_ERROR"),
    ((int,), {}, "RANDOMIZE_TYPE_ORIGIN_ERROR"),
    ((Union[None],), {}, "RANDOMIZE_TYPE_ORIGIN_ERROR"),
    ((int | str,), {"none_probability": 1.5}, "RANDOMIZE_PARAM_BOUNDS_ERROR"),
    ((int | str,), {"none_probability": -0.1}, "RANDOMIZE_PARAM_BOUNDS_ERROR"),
    ((int | str,), {"none_probability": "0.5"}, "RANDOMIZE_PARAM_TYPE_ERROR"),
    ((int | str,), {"none_probability": True}, "RANDOMIZE_PARAM_TYPE_ERROR"),
]
REFUSED_IDS = ["bare-union", "any", "int", "only-none", "above-one", "below-zero", "str", "bool"]


@pytest.mark.parametrize(("args", "kwargs", "error_name"), REFUSED, ids=REFUSED_IDS)
def test_a_bad_argument_is_refused_and_a_bare_union_does_not_give_none(args: tuple[Any, ...], kwargs: dict[str, Any], error_name: str) -> None:
    with pytest.raises(RandomizeError) as caught:
        randomize_union(*args, **kwargs)

    assert caught.value.error_name == error_name


def test_the_union_type_is_a_required_argument() -> None:
    with pytest.raises(TypeError):
        randomize_union()  # type: ignore[call-arg]
