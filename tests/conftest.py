import random

import pytest


@pytest.fixture(autouse=True)
def isolated_registry():
    from simplibs.randomize.registry import RANDOMIZERS

    registries = (RANDOMIZERS._user_randomizers, RANDOMIZERS._subclass_index)
    snapshots = [dict(registry) for registry in registries]
    try:
        yield
    finally:
        for registry, snapshot in zip(registries, snapshots, strict=True):
            registry.clear()
            registry.update(snapshot)


@pytest.fixture(autouse=True)
def seeded_random():
    state = random.getstate()
    random.seed(31)
    try:
        yield
    finally:
        random.setstate(state)
