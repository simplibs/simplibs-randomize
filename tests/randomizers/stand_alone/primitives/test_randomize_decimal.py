import pytest
from decimal import Decimal
from simplibs.randomize.randomizers.stand_alone.primitives.randomize_decimal import randomize_decimal
from simplibs.randomize.exceptions.RandomizeError import RandomizeError


def test_randomize_decimal_default():
    """Verifies default behavior returns a Decimal within range and quantized to -2 exponent."""
    result = randomize_decimal()
    assert isinstance(result, Decimal)
    assert Decimal("0.0") <= result <= Decimal("1000.0")
    # Verify quantization precision (up to 2 decimal places)
    assert result == result.quantize(Decimal("0.01"))


def test_randomize_decimal_custom_bounds_and_exponent():
    """Verifies successful generation with custom boundaries and specific exponents."""
    result = randomize_decimal(min_value=10.5, max_value=10.5, exponent=0)
    assert isinstance(result, Decimal)
    assert result == Decimal("10")


def test_randomize_decimal_invalid_types_raises_error():
    """Verifies that non-numeric bounds or non-integer exponent types raise unified RandomizeError."""
    with pytest.raises(RandomizeError) as exc_info:
        randomize_decimal(min_value="invalid")  # type: ignore

    assert isinstance(exc_info.value, RandomizeError)

    with pytest.raises(RandomizeError) as exc_info:
        randomize_decimal(exponent=-2.5)  # type: ignore

    assert isinstance(exc_info.value, RandomizeError)


def test_randomize_decimal_invalid_constraints_raises_error():
    """Verifies that invalid constraints (min > max or positive exponent) raise unified RandomizeError."""
    # min_value greater than max_value
    with pytest.raises(RandomizeError) as exc_info:
        randomize_decimal(min_value=100.0, max_value=50.0)

    assert isinstance(exc_info.value, RandomizeError)

    # positive exponent (must be non-positive <= 0)
    with pytest.raises(RandomizeError) as exc_info:
        randomize_decimal(exponent=1)

    assert isinstance(exc_info.value, RandomizeError)