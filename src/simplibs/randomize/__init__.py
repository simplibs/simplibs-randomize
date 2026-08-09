# Core Facade Functions
from .randomize import randomize
from .get_randomizer import get_randomizer
from .bulk_randomizer import bulk_randomizer

# Tools - decorator
from .tools.decorator import value_type_name

# Exceptions
from .exceptions import RandomizeError

# Registry - classes
from .registry.classes import (
    RegistryBase,
    RandomizersRegistry,
    LocalRegistry
)

# Registry - main global registry
from .registry import (
    RANDOMIZERS,
    add_randomizer,
    add_randomizers,
    remove_randomizer,
    remove_randomizers,
    reset_randomizers,
    subclass_search,
)

# Randomizers - registry dicts
from .randomizers import (
    ALL_DEFAULT,
    ALL_STAND_ALONE,
    ALL_TYPE_AWARE,
    ALL_META_TYPES,
    ALL_PRIMITIVES,
    ALL_TEMPORAL,
    ALL_SPECIAL,
    ALL_COLLECTIONS,
    ALL_STRUCTURAL,
)


# Meta Type Generators
from .randomizers.meta_types import (
    get_none,
    randomize_any
)

# Standalone Generators (Primitives)
from .randomizers.stand_alone.primitives import (
    randomize_bool,
    randomize_bytes,
    randomize_decimal,
    randomize_float,
    randomize_int,
    randomize_str,
)

# Standalone Generators (Special)
from .randomizers.stand_alone.special import (
    randomize_path,
    randomize_uuid,
)

# Standalone Generators (Temporal)
from .randomizers.stand_alone.temporal import (
    randomize_date,
    randomize_datetime,
    randomize_time,
    randomize_timedelta,
)

# Type-Aware Generators (Collections)
from .randomizers.type_aware.collections import (
    randomize_dict,
    randomize_list,
    randomize_set,
    randomize_tuple,
)

# Type-Aware Generators (Structural)
from .randomizers.type_aware.structural import (
    randomize_enum,
    randomize_literal,
    randomize_union,
)


__all__ = [
    # Core Facade Functions
    "randomize",
    "get_randomizer",
    "bulk_randomizer",
    # Tools
    "value_type_name",
    # Exceptions
    "RandomizeError",
    # Registry - classes
    "RegistryBase",
    "RandomizersRegistry",
    "LocalRegistry",
    # Registry - main global registry
    "RANDOMIZERS",
    "add_randomizer",
    "add_randomizers",
    "remove_randomizer",
    "remove_randomizers",
    "reset_randomizers",
    "subclass_search",
    # Registered Dictionaries & Sets
    "ALL_DEFAULT",
    "ALL_STAND_ALONE",
    "ALL_TYPE_AWARE",
    "ALL_META_TYPES",
    "ALL_PRIMITIVES",
    "ALL_TEMPORAL",
    "ALL_SPECIAL",
    "ALL_COLLECTIONS",
    "ALL_STRUCTURAL",
    # Meta Type Generators
    "get_none",
    "randomize_any",
    # Standalone Generators (Primitives)
    "randomize_bool",
    "randomize_bytes",
    "randomize_decimal",
    "randomize_float",
    "randomize_int",
    "randomize_str",
    # Standalone Generators (Special)
    "randomize_path",
    "randomize_uuid",
    # Standalone Generators (Temporal)
    "randomize_date",
    "randomize_datetime",
    "randomize_time",
    "randomize_timedelta",
    # Type-Aware Generators (Collections)
    "randomize_dict",
    "randomize_list",
    "randomize_set",
    "randomize_tuple",
    # Type-Aware Generators (Structural)
    "randomize_enum",
    "randomize_literal",
    "randomize_union",
]


_DESIGN_NOTES = """
# Subsystem Root Package: simplibs.randomize

## Conceptual Overview
- Type: Subsystem Entry Point & Public Facade.
- Purpose: Aggregates and re-exports core randomization orchestrators, individual randomizer 
  generators, default/collection dictionaries, local contextual registries, and domain exceptions.
- Role in Architecture: Functions as the public API contract for `simplibs.randomize`.

## Primary Public Facade

1. **`randomize(value_type, **kwargs)`:**
   - Top-level facade function for generating random instances of any target data type hint.
   - Handles type inspection, lookup dispatching, dynamic parameter metadata injection 
     (`@value_type_name`), and runtime exception wrapping.

2. **`get_randomizer(value_type)`:**
   - Multi-tier fallback lookup dispatcher used to resolve the matching generator callable 
     for a given type specification without executing value generation.

3. **`bulk_randomizer(*items, get_randomizers=False)`:**
   - Batch generator utility for efficiently processing multiple types or mapping definitions at once.

## Component Categories Re-Exported

- **Core Facade Functions:** 
  - `randomize`, `get_randomizer`, `bulk_randomizer`
- **Tools & Decorators:** 
  - `value_type_name`
- **Exceptions:** 
  - `RandomizeError`
- **Registry Classes:** 
  - `RegistryBase`, `RandomizersRegistry`, `LocalRegistry`
- **Global Registry & Management:** 
  - `RANDOMIZERS`, `add_randomizer`, `add_randomizers`, `remove_randomizer`, 
    `remove_randomizers`, `reset_randomizers`, `subclass_search`
- **Registered Dictionaries & Sets:** 
  - `ALL_DEFAULT`, `ALL_STAND_ALONE`, `ALL_TYPE_AWARE`, `ALL_META_TYPES`, 
    `ALL_PRIMITIVES`, `ALL_TEMPORAL`, `ALL_SPECIAL`, `ALL_COLLECTIONS`, `ALL_STRUCTURAL`
- **Individual Generator Callables:** 
  - Meta types (`get_none`, `randomize_any`), standalone primitives/special/temporal types, 
    and type-aware collection/structural generators.
"""