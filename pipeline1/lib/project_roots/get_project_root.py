import os
from typing import Any
from pipeline1.lib.variables_in_path_names import expand_path
from pipeline1.lib.logging import log
# from icecream import ic


def resolve_project_root(project: dict[str, Any]) -> str:
    # project['sourceCodeRoot'] is the directory where the source code is located
    # In the past, this was named 'source_code_path'.
    # project['p1ProjectPath'] is the directory where the project.json file is located.
    # The two are not always the same. 'sourceCodeRoot' is preferred.
    
    if project.get('sourceCodeRoot'):
        return project['sourceCodeRoot']

    if project.get('source_code_path'):
        return project['source_code_path']

    if project.get('p1ProjectPath'):
        return project['p1ProjectPath']

    log.warn(f"Project root could not be determined for {project['projectId']}")
    return ""


def get_project_root(project: dict[str, Any]) -> str:
    project_root = resolve_project_root(project)
    if not project_root:
        return ''

    project_root = expand_path(project_root)
    if not os.path.isdir(project_root):
        log.warn(f"Project root path {project_root} does not exist.")
        return ''

    return project_root

