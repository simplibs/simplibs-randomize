from simplibs.randomize.registry.state.get_current_registry import get_current_registry
from simplibs.randomize.registry.state.CURRENT_REGISTRY import CURRENT_REGISTRY
from simplibs.randomize.registry import RANDOMIZERS
from simplibs.randomize.registry.classes.RandomizersRegistry import RandomizersRegistry


def test_get_current_registry_fallback_to_global() -> None:
    token = CURRENT_REGISTRY.set(None)
    try:
        active_registry = get_current_registry()
        assert active_registry is RANDOMIZERS
    finally:
        CURRENT_REGISTRY.reset(token)


def test_get_current_registry_with_active_instance() -> None:
    registry = RandomizersRegistry()
    token = CURRENT_REGISTRY.set(registry)

    try:
        active_registry = get_current_registry()
        assert active_registry is registry
        assert active_registry is not RANDOMIZERS
    finally:
        CURRENT_REGISTRY.reset(token)