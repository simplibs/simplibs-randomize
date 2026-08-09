import pytest
from simplibs.randomize.registry.classes.LocalRegistry import LocalRegistry
from simplibs.randomize.registry import RANDOMIZERS


def dummy_generator_local(type_hint=None):
    return "local_key_checker"


def dummy_generator_global(type_hint=None):
    return "global_key_checker"


def test_local_key_checkers_defaults():
    """Verifies get_default_keys returns a tuple containing built-in default keys."""
    registry = LocalRegistry()
    defaults = registry.get_default_keys()

    assert isinstance(defaults, tuple)
    assert len(defaults) > 0
    assert int in defaults


def test_local_key_checkers_local_and_global_keys():
    """Verifies local and global user/subclass key getters and override checkers work correctly across tiers."""
    registry = LocalRegistry()

    class LocalType:
        pass

    class GlobalType:
        pass

    # Before registration
    assert registry.has_local_user_override(LocalType) is False
    assert registry.has_global_user_override(GlobalType) is False
    assert LocalType not in registry.get_local_users_keys()
    assert GlobalType not in registry.get_global_users_keys()

    # Setup global override
    RANDOMIZERS[GlobalType] = dummy_generator_global
    try:
        # Setup local override
        registry[LocalType] = dummy_generator_local

        # Check local checks
        assert registry.has_local_user_override(LocalType) is True
        assert registry.has_global_user_override(LocalType) is False
        assert LocalType in registry.get_local_users_keys()
        assert LocalType in registry.get_local_subclass_keys()

        # Check global checks from local registry
        assert registry.has_global_user_override(GlobalType) is True
        assert registry.has_local_user_override(GlobalType) is False
        assert GlobalType in registry.get_global_users_keys()
        assert GlobalType in registry.get_global_subclass_keys()

        # Verify return types are tuples
        assert isinstance(registry.get_local_users_keys(), tuple)
        assert isinstance(registry.get_local_subclass_keys(), tuple)
        assert isinstance(registry.get_global_users_keys(), tuple)
        assert isinstance(registry.get_global_subclass_keys(), tuple)

    finally:
        if GlobalType in RANDOMIZERS._user_randomizers:
            del RANDOMIZERS._user_randomizers[GlobalType]


def test_local_key_checkers_get_keys_overview():
    """Verifies get_keys_overview returns a dictionary grouped by all local, global, and default storage tiers as tuples."""
    registry = LocalRegistry()

    class LocalType:
        pass

    class GlobalType:
        pass

    RANDOMIZERS[GlobalType] = dummy_generator_global
    try:
        registry[LocalType] = dummy_generator_local

        overview = registry.get_keys_overview()

        assert isinstance(overview, dict)
        assert "local_user_overrides" in overview
        assert "local_subclass_index" in overview
        assert "global_user_overrides" in overview
        assert "global_subclass_index" in overview
        assert "defaults" in overview

        assert isinstance(overview["local_user_overrides"], tuple)
        assert isinstance(overview["local_subclass_index"], tuple)
        assert isinstance(overview["global_user_overrides"], tuple)
        assert isinstance(overview["global_subclass_index"], tuple)
        assert isinstance(overview["defaults"], tuple)

        assert LocalType in overview["local_user_overrides"]
        assert LocalType in overview["local_subclass_index"]
        assert GlobalType in overview["global_user_overrides"]
        assert GlobalType in overview["global_subclass_index"]
        assert int in overview["defaults"]

    finally:
        if GlobalType in RANDOMIZERS._user_randomizers:
            del RANDOMIZERS._user_randomizers[GlobalType]