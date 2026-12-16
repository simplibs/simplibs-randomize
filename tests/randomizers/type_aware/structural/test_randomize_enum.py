from enum import Enum, EnumType, IntEnum
from typing import Any

import pytest
from simplibs.randomize.exceptions import RandomizeError
from simplibs.randomize.randomizers.type_aware.structural import randomize_enum


class Color(Enum):
    RED = 1
    GREEN = 2
    BLUE = 3


class Level(IntEnum):
    LOW = 1
    HIGH = 2


class Empty(Enum):
    pass


def test_a_member_of_the_enum_is_returned() -> None:
    assert all(type(randomize_enum(Color)) is Color for _ in range(30))


def test_every_member_can_be_returned() -> None:
    assert {randomize_enum(Color) for _ in range(200)} == set(Color)


def test_an_int_enum_gives_its_own_members() -> None:
    assert {randomize_enum(Level) for _ in range(50)} == {Level.LOW, Level.HIGH}


@pytest.mark.parametrize(
    "make_exclude",
    [
        lambda: [Color.RED, Color.GREEN],
        lambda: (Color.RED, Color.GREEN),
        lambda: {Color.RED, Color.GREEN},
        lambda: iter([Color.RED, Color.GREEN]),
    ],
    ids=["list", "tuple", "set", "iterator"],
)
def test_excluded_members_are_never_returned(make_exclude: Any) -> None:
    assert all(randomize_enum(Color, exclude=make_exclude()) is Color.BLUE for _ in range(30))


def test_an_empty_exclusion_changes_nothing() -> None:
    assert {randomize_enum(Color, exclude=[]) for _ in range(200)} == set(Color)


def test_the_exclusion_does_not_change_the_enum_or_the_argument() -> None:
    exclude = [Color.RED]

    randomize_enum(Color, exclude=exclude)

    assert exclude == [Color.RED]
    assert list(Color) == [Color.RED, Color.GREEN, Color.BLUE]


REFUSED = [
    ((Enum,), {}, "RANDOMIZE_ENUM_EMPTY_ERROR"),
    ((Empty,), {}, "RANDOMIZE_ENUM_EMPTY_ERROR"),
    ((EnumType,), {}, "RANDOMIZE_TYPE_ORIGIN_ERROR"),
    ((Any,), {}, "RANDOMIZE_TYPE_ORIGIN_ERROR"),
    ((int,), {}, "RANDOMIZE_TYPE_ORIGIN_ERROR"),
    ((5,), {}, "RANDOMIZE_PARAM_TYPE_ERROR"),
    ((Color,), {"exclude": 5}, "RANDOMIZE_PARAM_TYPE_ERROR"),
    ((Color,), {"exclude": [Level.LOW]}, "RANDOMIZE_ENUM_INVALID_MEMBER_ERROR"),
    ((Color,), {"exclude": list(Color)}, "RANDOMIZE_ENUM_NO_MEMBERS_LEFT_ERROR"),
]
REFUSED_IDS = ["bare-enum", "no-members", "enum-type", "any", "int-class", "not-a-class", "exclude-not-iterable", "exclude-foreign-member", "exclude-all"]


@pytest.mark.parametrize(("args", "kwargs", "error_name"), REFUSED, ids=REFUSED_IDS)
def test_a_bad_argument_is_refused_and_a_bare_enum_does_not_give_none(args: tuple[Any, ...], kwargs: dict[str, Any], error_name: str) -> None:
    with pytest.raises(RandomizeError) as caught:
        randomize_enum(*args, **kwargs)

    assert caught.value.error_name == error_name


def test_the_enum_type_is_a_required_argument() -> None:
    with pytest.raises(TypeError):
        randomize_enum()  # type: ignore[call-arg]
