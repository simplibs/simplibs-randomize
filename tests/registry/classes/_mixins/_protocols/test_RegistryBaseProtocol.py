# Tested registries and protocol
from simplibs.randomize.registry.classes.RandomizersRegistry import RandomizersRegistry
from simplibs.randomize.registry.classes.LocalRegistry import LocalRegistry
from simplibs.randomize.registry.classes._mixins._protocols.RegistryBaseProtocol import RegistryBaseProtocol


# ---------------------------------------------------------
# Protocol Compliance Tests
# ---------------------------------------------------------

def test_randomizers_registry_conforms_to_protocol() -> None:
    """Verifies that RandomizersRegistry satisfies the RegistryBaseProtocol contract."""
    registry = RandomizersRegistry()
    assert isinstance(registry, RegistryBaseProtocol)


def test_local_registry_conforms_to_protocol() -> None:
    """Verifies that LocalRegistry satisfies the RegistryBaseProtocol contract."""
    registry = LocalRegistry()
    assert isinstance(registry, RegistryBaseProtocol)