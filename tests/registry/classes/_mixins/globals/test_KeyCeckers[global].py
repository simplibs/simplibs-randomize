import pytest
from simplibs.randomize.registry.classes.RandomizersRegistry import RandomizersRegistry


def dummy_generator(type_hint=None):
    return "key_checker_dummy"


def test_key_checkers_defaults():
    """Verifies get_default_keys returns a tuple containing built-in default keys."""
    registry = RandomizersRegistry()
    defaults = registry.get_default_keys()

    assert isinstance(defaults, tuple)
    assert len(defaults) > 0
    # int should be among default keys
    assert int in defaults


def test_key_checkers_user_and_subclass_keys():
    """Verifies get_users_keys, get_subclass_keys, and has_user_override track user registrations correctly."""
    registry = RandomizersRegistry()

    class CustomType:
        pass

    # Before registration
    assert registry.has_user_override(CustomType) is False
    assert CustomType not in registry.get_users_keys()
    assert CustomType not in registry.get_subclass_keys()

    # After registration (registering a class populates both user overrides and subclass index)
    registry[CustomType] = dummy_generator

    assert registry.has_user_override(CustomType) is True

    users_keys = registry.get_users_keys()
    subclass_keys = registry.get_subclass_keys()

    assert isinstance(users_keys, tuple)
    assert isinstance(subclass_keys, tuple)
    assert CustomType in users_keys
    assert CustomType in subclass_keys


def test_key_checkers_get_keys_overview():
    """Verifies get_keys_overview returns a properly structured dictionary grouped by storage layers as tuples."""
    registry = RandomizersRegistry()

    class CustomType:
        pass

    registry[CustomType] = dummy_generator

    overview = registry.get_keys_overview()

    assert isinstance(overview, dict)
    assert "user_overrides" in overview
    assert "subclass_index" in overview
    assert "defaults" in overview

    assert isinstance(overview["user_overrides"], tuple)
    assert isinstance(overview["subclass_index"], tuple)
    assert isinstance(overview["defaults"], tuple)

    assert CustomType in overview["user_overrides"]
    assert CustomType in overview["subclass_index"]
    assert int in overview["defaults"]