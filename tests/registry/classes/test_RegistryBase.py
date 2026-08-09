import pytest
from collections.abc import Mapping
from simplibs.randomize.registry.classes.RegistryBase import RegistryBase
from simplibs.randomize.registry.state._CURRENT_REGISTRY import _CURRENT_REGISTRY


class ConcreteRegistry(RegistryBase):
    """Minimal concrete implementation of RegistryBase for testing purposes."""

    def has_subclasses(self) -> bool:
        return False

    def subclass_search(self, value_type):
        return None

    def __getitem__(self, key):
        raise KeyError(key)

    def __setitem__(self, key, value):
        pass

    def __delitem__(self, key):
        raise KeyError(key)

    def __iter__(self):
        return iter([])

    def __len__(self):
        return 0


def test_registry_base_cannot_be_instantiated_directly():
    """Verifies that RegistryBase is abstract and cannot be instantiated directly."""
    with pytest.raises(TypeError):
        RegistryBase()


def test_registry_base_default_randomizers_property():
    """Verifies that _default_randomizers returns a mapping and is protected."""
    registry = ConcreteRegistry()
    defaults = registry._default_randomizers
    assert isinstance(defaults, Mapping)
    assert len(defaults) > 0


def test_registry_base_context_manager_activation():
    """Verifies that using the registry as a context manager sets and resets _CURRENT_REGISTRY correctly."""
    registry = ConcreteRegistry()

    # Before entering, context should be None (or whatever it was)
    assert _CURRENT_REGISTRY.get() is not registry

    with registry as active_reg:
        assert active_reg is registry
        assert _CURRENT_REGISTRY.get() is registry

    # After exiting, context should be restored
    assert _CURRENT_REGISTRY.get() is not registry


def test_registry_base_nested_context_managers():
    """Verifies that nested context manager blocks manage token stacks and context correctly."""
    reg1 = ConcreteRegistry()
    reg2 = ConcreteRegistry()

    assert _CURRENT_REGISTRY.get() is not reg1
    assert _CURRENT_REGISTRY.get() is not reg2

    with reg1:
        assert _CURRENT_REGISTRY.get() is reg1

        with reg2:
            assert _CURRENT_REGISTRY.get() is reg2

        # Should revert back to reg1 after exiting inner block
        assert _CURRENT_REGISTRY.get() is reg1

    assert _CURRENT_REGISTRY.get() is not reg1