from contextvars import ContextVar
from simplibs.randomize.registry.state.CURRENT_REGISTRY import CURRENT_REGISTRY
from simplibs.randomize.registry.classes.RandomizersRegistry import RandomizersRegistry


def test_current_registry_is_context_var() -> None:
    assert isinstance(CURRENT_REGISTRY, ContextVar)


def test_current_registry_default_value() -> None:
    assert CURRENT_REGISTRY.get() is None


def test_current_registry_set_and_get() -> None:
    registry = RandomizersRegistry()
    token = CURRENT_REGISTRY.set(registry)

    try:
        assert CURRENT_REGISTRY.get() is registry
    finally:
        CURRENT_REGISTRY.reset(token)

    assert CURRENT_REGISTRY.get() is None