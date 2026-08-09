import pytest
from simplibs.randomize.randomizers.type_aware.collections.randomize_dict import randomize_dict
from simplibs.randomize.registry import RANDOMIZERS
from simplibs.randomize.exceptions.RandomizeError import RandomizeError


def dummy_key_gen():
    return "key_val"


def dummy_value_gen():
    return 99


def test_randomize_dict_success_parameterized():
    """Verifies successful dictionary generation with parameterized type hints and length bounds."""

    class CustomKey:
        pass

    class CustomVal:
        pass

    try:
        RANDOMIZERS[CustomKey] = dummy_key_gen
        RANDOMIZERS[CustomVal] = dummy_value_gen

        # Generate dictionary matching dict[CustomKey, CustomVal]
        result = randomize_dict(dict[CustomKey, CustomVal], min_length=2, max_length=2)

        assert isinstance(result, dict)
        assert len(result) <= 2
        for k, v in result.items():
            assert k == "key_val"
            assert v == 99

    finally:
        for t in (CustomKey, CustomVal):
            if t in RANDOMIZERS._user_randomizers:
                del RANDOMIZERS._user_randomizers[t]


def test_randomize_dict_default_fallback():
    """Verifies that passing bare dict defaults to dict[str, str]."""
    # Bare dict should resolve successfully without raising validation errors
    result = randomize_dict(dict, min_length=1, max_length=1)
    assert isinstance(result, dict)
    assert len(result) == 1


def test_randomize_dict_zero_length():
    """Verifies that zero length bounds produce an empty dictionary."""
    result = randomize_dict(dict[str, int], min_length=0, max_length=0)
    assert isinstance(result, dict)
    assert len(result) == 0


def test_randomize_dict_invalid_type_origin_raises_error():
    """Verifies that non-dict type hints raise unified RandomizeError."""
    with pytest.raises(RandomizeError) as exc_info:
        randomize_dict(list[int])  # type: ignore

    assert isinstance(exc_info.value, RandomizeError)


def test_randomize_dict_invalid_length_bounds_raises_error():
    """Verifies that invalid length constraints raise unified RandomizeError."""
    # min_length greater than max_length
    with pytest.raises(RandomizeError) as exc_info:
        randomize_dict(dict[str, str], min_length=5, max_length=2)

    assert isinstance(exc_info.value, RandomizeError)

    # negative length
    with pytest.raises(RandomizeError) as exc_info:
        randomize_dict(dict[str, str], min_length=-1, max_length=3)

    assert isinstance(exc_info.value, RandomizeError)