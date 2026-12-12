import os
from typing import Any
from pipeline1.lib.config import config
from pipeline1.registry.add_project.list_projects import list_projects
from pipeline1.registry.create_blank_registry import create_blank_registry
from pipeline1.registry.remote_projects.fetch_remote_projects import fetch_remote_projects
from pipeline1.registry.steps.scan_all_steps_overload import scan_all_steps_overload
# from icecream import ic


def get_project_registry() -> list[dict[str, Any]]:
    registry_file = f"{config['working_dir']}/project_registry.csv"

    if not os.path.exists(registry_file):
        create_blank_registry('project')
        fetch_remote_projects()
        scan_all_steps_overload(list_projects())
    
    return list_projects()

