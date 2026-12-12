from pipeline1.registry.get_registries import get_project_registry
from pipeline1.registry.steps.scan_all_steps_overload import scan_all_steps_overload


def scan_all_steps() -> None:
    project_registry = get_project_registry()
    scan_all_steps_overload(project_registry)
