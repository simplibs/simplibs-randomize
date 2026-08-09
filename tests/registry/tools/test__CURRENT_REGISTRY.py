from contextvars import ContextVar
from simplibs.randomize.registry.state._CURRENT_REGISTRY import _CURRENT_REGISTRY
from simplibs.randomize.registry.classes.RandomizersRegistry import RandomizersRegistry


def test_current_registry_is_context_var():
    """Verifies that _CURRENT_REGISTRY is an instance of ContextVar."""
    assert isinstance(_CURRENT_REGISTRY, ContextVar)


def test_current_registry_default_value():
    """Verifies that the default value of _CURRENT_REGISTRY is None."""
    assert _CURRENT_REGISTRY.get() is None


def test_current_registry_set_and_get():
    """Verifies that setting and getting a registry in ContextVar works correctly."""
    registry = RandomizersRegistry()
    token = _CURRENT_REGISTRY.set(registry)

    try:
        assert _CURRENT_REGISTRY.get() is registry
    finally:
        _CURRENT_REGISTRY.reset(token)

    assert _CURRENT_REGISTRY.get() is None