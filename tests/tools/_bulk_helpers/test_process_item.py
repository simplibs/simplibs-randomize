import pytest
from simplibs.randomize.tools._bulk_helpers.process_item import process_item
from simplibs.randomize.registry import RANDOMIZERS


def dummy_generator_with_prefix(type_hint=None, prefix="default"):
    return f"{prefix}_value"


def test_process_item_get_randomizers_mode() -> None:
    class CustomType:
        pass

    try:
        RANDOMIZERS[CustomType] = dummy_generator_with_prefix

        # Test with standalone type hint
        res_callable = process_item(CustomType, get_randomizers=True)
        assert res_callable is dummy_generator_with_prefix

        # Test with 2-tuple format (kwargs should be ignored in get_randomizers mode)
        res_tuple = process_item((CustomType, {"prefix": "ignored"}), get_randomizers=True)
        assert res_tuple is dummy_generator_with_prefix

    finally:
        if CustomType in RANDOMIZERS._user_randomizers:
            del RANDOMIZERS._user_randomizers[CustomType]


def test_process_item_generation_mode_standalone() -> None:
    class CustomType:
        pass

    try:
        RANDOMIZERS[CustomType] = dummy_generator_with_prefix

        result = process_item(CustomType, get_randomizers=False)
        assert result == "default_value"

    finally:
        if CustomType in RANDOMIZERS._user_randomizers:
            del RANDOMIZERS._user_randomizers[CustomType]


def test_process_item_generation_mode_with_kwargs_tuple() -> None:
    class CustomType:
        pass

    try:
        RANDOMIZERS[CustomType] = dummy_generator_with_prefix

        # Pass kwargs via 2-tuple item specification
        result = process_item((CustomType, {"prefix": "custom"}), get_randomizers=False)
        assert result == "custom_value"

    finally:
        if CustomType in RANDOMIZERS._user_randomizers:
            del RANDOMIZERS._user_randomizers[CustomType]