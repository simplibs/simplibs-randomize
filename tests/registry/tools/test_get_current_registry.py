from simplibs.randomize.registry.state.get_current_registry import get_current_registry
from simplibs.randomize.registry.state._CURRENT_REGISTRY import _CURRENT_REGISTRY
from simplibs.randomize.registry import RANDOMIZERS
from simplibs.randomize.registry.classes.RandomizersRegistry import RandomizersRegistry


def test_get_current_registry_fallback_to_global():
    """Verifies that get_current_registry falls back to RANDOMIZERS when context is None."""
    token = _CURRENT_REGISTRY.set(None)
    try:
        active_registry = get_current_registry()
        assert active_registry is RANDOMIZERS
    finally:
        _CURRENT_REGISTRY.reset(token)


def test_get_current_registry_with_active_instance():
    """Verifies that get_current_registry returns the active context registry when set."""
    registry = RandomizersRegistry()
    token = _CURRENT_REGISTRY.set(registry)

    try:
        active_registry = get_current_registry()
        assert active_registry is registry
        assert active_registry is not RANDOMIZERS
    finally:
        _CURRENT_REGISTRY.reset(token)