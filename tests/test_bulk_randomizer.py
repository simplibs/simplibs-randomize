import pytest
from simplibs.randomize.bulk_randomizer import bulk_randomizer
from simplibs.randomize.registry import RANDOMIZERS


def dummy_generator_prefix(type_hint=None, prefix="val"):
    return f"{prefix}_gen"


def test_bulk_randomizer_positional_values():
    """Verifies bulk_randomizer returns a tuple of generated values for multiple positional arguments."""
    class TypeA: pass
    class TypeB: pass

    try:
        RANDOMIZERS[TypeA] = dummy_generator_prefix
        RANDOMIZERS[TypeB] = dummy_generator_prefix

        # Mix of standalone type and 2-tuple with kwargs
        result = bulk_randomizer(
            TypeA,
            (TypeB, {"prefix": "custom"})
        )

        assert isinstance(result, tuple)
        assert len(result) == 2
        assert result[0] == "val_gen"
        assert result[1] == "custom_gen"

    finally:
        for t in (TypeA, TypeB):
            if t in RANDOMIZERS._user_randomizers:
                del RANDOMIZERS._user_randomizers[t]


def test_bulk_randomizer_dictionary_values():
    """Verifies bulk_randomizer returns a dictionary preserving keys when a single dict argument is passed."""
    class TypeX: pass

    try:
        RANDOMIZERS[TypeX] = dummy_generator_prefix

        spec_dict = {
            "field_1": TypeX,
            "field_2": (TypeX, {"prefix": "dict_custom"})
        }

        result = bulk_randomizer(spec_dict)

        assert isinstance(result, dict)
        assert result["field_1"] == "val_gen"
        assert result["field_2"] == "dict_custom_gen"

    finally:
        if TypeX in RANDOMIZERS._user_randomizers:
            del RANDOMIZERS._user_randomizers[TypeX]


def test_bulk_randomizer_get_randomizers_mode():
    """Verifies bulk_randomizer returns raw callables when get_randomizers=True for both tuples and dicts."""
    class TypeC: pass

    try:
        RANDOMIZERS[TypeC] = dummy_generator_prefix

        # 1. Positional variant with get_randomizers=True
        pos_res = bulk_randomizer(TypeC, get_randomizers=True)
        assert isinstance(pos_res, tuple)
        assert pos_res[0] is dummy_generator_prefix

        # 2. Dictionary variant with get_randomizers=True
        dict_res = bulk_randomizer({"c": TypeC}, get_randomizers=True)
        assert isinstance(dict_res, dict)
        assert dict_res["c"] is dummy_generator_prefix

    finally:
        if TypeC in RANDOMIZERS._user_randomizers:
            del RANDOMIZERS._user_randomizers[TypeC]