# Tested registry and protocol
from simplibs.randomize.registry.classes.RandomizersRegistry import RandomizersRegistry
from simplibs.randomize.registry.classes._mixins._protocols.RandomizersRegistryProtocol import RandomizersRegistryProtocol


# ---------------------------------------------------------
# Protocol Compliance Tests
# ---------------------------------------------------------

def test_randomizers_registry_conforms_to_specific_protocol() -> None:
    """Verifies that RandomizersRegistry satisfies the RandomizersRegistryProtocol contract at runtime."""
    registry = RandomizersRegistry()
    assert isinstance(registry, RandomizersRegistryProtocol)