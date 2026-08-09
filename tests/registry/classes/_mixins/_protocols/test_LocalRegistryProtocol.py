# Tested registry and protocol
from simplibs.randomize.registry.classes.LocalRegistry import LocalRegistry
from simplibs.randomize.registry.classes._mixins._protocols.LocalRegistryProtocol import LocalRegistryProtocol


# ---------------------------------------------------------
# Protocol Compliance Tests
# ---------------------------------------------------------

def test_local_registry_conforms_to_specific_protocol() -> None:
    """Verifies that LocalRegistry satisfies the LocalRegistryProtocol contract at runtime."""
    registry = LocalRegistry()
    assert isinstance(registry, LocalRegistryProtocol)