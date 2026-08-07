# Inners
from .validate_version_is_int import validate_version_is_int
from .validate_version_is_supported import validate_version_is_supported, SUPPORTED_UUID_VERSIONS


_DESIGN_NOTES = """
# UUID Validations Sub-Package

## Purpose
Provides specialized validation and exception-raising utilities for `randomize_uuid()`.

## Exported Functions

| Function                        | Description                                                                                     |
| :------------------------------ | :---------------------------------------------------------------------------------------------- |
| `validate_version_is_int`       | Enforces that `version` is strictly an integer.                                                 |
| `validate_version_is_supported` | Enforces that `version` is among the supported UUID versions (`SUPPORTED_UUID_VERSIONS`).       |
"""