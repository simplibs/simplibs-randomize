import asyncio
import threading
from collections.abc import Mapping
from types import MappingProxyType
from typing import Any

import pytest
from simplibs.randomize.registry.classes.RegistryBase import RegistryBase
from simplibs.randomize.registry.state import CURRENT_REGISTRY


class ConcreteRegistry(RegistryBase):
    def has_subclasses(self) -> bool:
        return False

    def subclass_search(self, value_type: Any) -> None:
        return None

    def __getitem__(self, key: Any) -> Any:
        raise KeyError(key)

    def __setitem__(self, key: Any, value: Any) -> None:
        pass

    def __delitem__(self, key: Any) -> None:
        raise KeyError(key)

    def __iter__(self) -> Any:
        return iter([])

    def __len__(self) -> int:
        return 0


def test_the_base_cannot_be_instantiated_directly() -> None:
    with pytest.raises(TypeError):
        RegistryBase()  # type: ignore[abstract]


def test_the_default_randomizers_are_a_read_only_mapping() -> None:
    defaults = ConcreteRegistry()._default_randomizers

    assert isinstance(defaults, Mapping)
    assert isinstance(defaults, MappingProxyType)
    assert len(defaults) > 0
    with pytest.raises(TypeError):
        defaults[int] = lambda: 1  # type: ignore[index]


def test_the_default_randomizers_cannot_be_replaced_through_the_property() -> None:
    with pytest.raises(AttributeError):
        ConcreteRegistry()._default_randomizers = {}  # type: ignore[misc]


def test_the_registry_is_active_only_inside_the_with_block() -> None:
    registry = ConcreteRegistry()

    assert CURRENT_REGISTRY.get() is not registry
    with registry as active:
        assert active is registry
        assert CURRENT_REGISTRY.get() is registry
    assert CURRENT_REGISTRY.get() is not registry


def test_the_previous_registry_is_restored_after_a_nested_block() -> None:
    outer, inner = ConcreteRegistry(), ConcreteRegistry()

    with outer:
        with inner:
            assert CURRENT_REGISTRY.get() is inner
        assert CURRENT_REGISTRY.get() is outer
    assert CURRENT_REGISTRY.get() is not outer


def test_the_same_instance_can_be_entered_twice_in_a_row() -> None:
    registry = ConcreteRegistry()

    with registry:
        with registry:
            assert CURRENT_REGISTRY.get() is registry
        assert CURRENT_REGISTRY.get() is registry
    assert CURRENT_REGISTRY.get() is not registry


def test_the_registry_is_restored_when_the_block_raises() -> None:
    registry = ConcreteRegistry()

    with pytest.raises(RuntimeError):
        with registry:
            raise RuntimeError("boom")

    assert CURRENT_REGISTRY.get() is not registry


def test_one_instance_used_by_two_threads_at_the_same_time() -> None:
    registry = ConcreteRegistry()
    a_entered, b_entered, a_left = threading.Event(), threading.Event(), threading.Event()
    seen: dict[str, Any] = {}

    def thread_a() -> None:
        with registry:
            a_entered.set()
            b_entered.wait(timeout=5)
            seen["a_inside"] = CURRENT_REGISTRY.get()
        seen["a_after"] = CURRENT_REGISTRY.get()
        a_left.set()

    def thread_b() -> None:
        a_entered.wait(timeout=5)
        with registry:
            b_entered.set()
            a_left.wait(timeout=5)
            seen["b_inside"] = CURRENT_REGISTRY.get()
        seen["b_after"] = CURRENT_REGISTRY.get()

    threads = [threading.Thread(target=thread_a), threading.Thread(target=thread_b)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join(timeout=10)

    assert seen["a_inside"] is registry
    assert seen["b_inside"] is registry
    assert seen["a_after"] is not registry
    assert seen["b_after"] is not registry


def test_one_instance_used_by_asyncio_tasks_that_leave_in_the_order_they_entered() -> None:
    registry = ConcreteRegistry()
    seen: list[tuple[str, bool]] = []

    async def worker(name: str, entered: asyncio.Event, may_leave: asyncio.Event) -> None:
        with registry:
            entered.set()
            await may_leave.wait()
            seen.append((name, CURRENT_REGISTRY.get() is registry))
        seen.append((name + "-after", CURRENT_REGISTRY.get() is not registry))

    async def main() -> None:
        a_entered, b_entered = asyncio.Event(), asyncio.Event()
        a_may_leave, b_may_leave = asyncio.Event(), asyncio.Event()
        task_a = asyncio.create_task(worker("a", a_entered, a_may_leave))
        await a_entered.wait()
        task_b = asyncio.create_task(worker("b", b_entered, b_may_leave))
        await b_entered.wait()
        a_may_leave.set()
        await task_a
        b_may_leave.set()
        await task_b

    asyncio.run(main())

    assert seen == [("a", True), ("a-after", True), ("b", True), ("b-after", True)]


def test_one_instance_used_by_many_asyncio_tasks_in_a_mixed_order() -> None:
    registry = ConcreteRegistry()
    results: list[bool] = []

    async def worker(delay: float) -> None:
        with registry:
            await asyncio.sleep(delay)
            results.append(CURRENT_REGISTRY.get() is registry)
        results.append(CURRENT_REGISTRY.get() is not registry)

    async def main() -> None:
        await asyncio.gather(*(worker(delay) for delay in (0.03, 0.01, 0.02, 0.0, 0.015)))

    asyncio.run(main())

    assert all(results)
    assert len(results) == 10
