from typing import Any

from pipeline1.registry.get_project_registry import get_project_registry
from pipeline1.registry.get_step_registry import get_step_registry
# from icecream import ic

def get_registries() -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    return get_project_registry(), get_step_registry()
