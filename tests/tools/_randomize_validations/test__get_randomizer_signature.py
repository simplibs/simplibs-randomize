import functools
from typing import Any, Callable

import pytest
from simplibs.randomize.tools._randomize_validations._get_randomizer_signature import _get_randomizer_signature


def with_keywords(*, min_value: int = 0, max_value: int = 10) -> int:
    return min_value


def with_kwargs(**kwargs: Any) -> None:
    return None


class WithCall:
    def __call__(self, x: int) -> int:
        return x


class Unnamed:
    def __call__(self) -> None:
        return None


def test_the_name_and_the_signature_are_returned() -> None:
    assert _get_randomizer_signature(with_keywords) == "with_keywords(*, min_value: int = 0, max_value: int = 10) -> int"


def test_a_kwargs_only_function_is_described() -> None:
    assert _get_randomizer_signature(with_kwargs) == "with_kwargs(**kwargs: Any) -> None"


def test_a_lambda_is_described_by_its_name() -> None:
    assert _get_randomizer_signature(lambda *_: 1) == "<lambda>(*_)"


def test_a_partial_has_no_name_so_its_text_stands_in() -> None:
    result = _get_randomizer_signature(functools.partial(with_keywords, min_value=5))

    assert result.startswith("functools.partial(")
    assert "(*, min_value: int = 5, max_value: int = 10)" in result


def test_a_callable_instance_is_described_by_its_text() -> None:
    result = _get_randomizer_signature(WithCall())

    assert "WithCall" in result and "(x: int) -> int" in result


@pytest.mark.parametrize("randomizer", [print, max], ids=["print", "max"])
def test_a_builtin_gives_a_name_and_some_signature_text(randomizer: Callable[..., Any]) -> None:
    result = _get_randomizer_signature(randomizer)

    assert result.startswith(randomizer.__name__ + "(")
    assert result.endswith(")") or "->" in result


def test_an_unavailable_signature_gives_only_the_name() -> None:
    class Hidden:
        __name__ = "hidden"
        __signature__ = None

        def __call__(self) -> None:
            return None

    hidden = Hidden()
    hidden.__signature__ = "not a signature"  # type: ignore[assignment]

    assert _get_randomizer_signature(hidden) == "hidden(...)"
