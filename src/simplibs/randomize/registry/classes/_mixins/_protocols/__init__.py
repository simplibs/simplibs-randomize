# Inners
from .RegistryBaseProtocol import RegistryBaseProtocol
from .RandomizersRegistryProtocol import RandomizersRegistryProtocol
from .LocalRegistryProtocol import LocalRegistryProtocol


_DESIGN_NOTES = """
# Registry Protocols Package

## Purpose
Provides structural typing protocols defining public interface contracts for registry base classes and concrete implementations.

## Exported Protocols

| Component                      | Type     | Description                                                                                     |
| :----------------------------- | :------- | :---------------------------------------------------------------------------------------------- |
| `RegistryBaseProtocol`         | Protocol | Defines the core mapping contract, abstract methods, and context manager support.               |
| `RandomizersRegistryProtocol`  | Protocol | Extends base protocol with global inspection helpers, explicit manipulation actions, and API.   |
| `LocalRegistryProtocol`        | Protocol | Extends base protocol with dual-layer introspection and local/global management interface.      |
"""