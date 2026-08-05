from types import MappingProxyType
from pathlib import Path
from uuid import UUID
# Inners
from .randomize_path import randomize_path
from .randomize_uuid import randomize_uuid


ALL_SPECIAL = MappingProxyType({
    Path: randomize_path,
    UUID: randomize_uuid,
})
