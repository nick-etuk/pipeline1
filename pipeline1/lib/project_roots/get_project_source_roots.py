from pipeline1.lib.context import get_context
from pipeline1.lib.logging import log


def get_project_source_roots(project_registry: list[dict]) -> dict[str, str]:

    roots = {}
    for project in project_registry:
        project_id = project['projectId']
        project_root = get_context(key=project_id, group='project_roots')
        if not project_root:
            log.warn(f"Project root not saved in context for {project['projectId']}")
            continue

        roots[project_id] = project_root

    return roots
