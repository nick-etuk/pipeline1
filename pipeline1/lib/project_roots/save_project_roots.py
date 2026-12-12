from pipeline1.lib.context import get_context, set_context
from pipeline1.lib.project_roots.get_project_root import get_project_root


def save_project_roots(project_registry: list[dict], refresh: bool = False) -> dict[str, str]:
    """
    Save the project roots to the context for each project in the registry.
    """

    roots = {}
    for project in project_registry:
        project_id = project['projectId']
        if not refresh:
            project_root = get_context(key=project_id, group='project_roots')
            if project_root:
                roots[project_id] = project_root
                continue

        project_root = get_project_root(project)
        if not project_root:
            continue

        roots[project_id] = project_root
        set_context(key=project_id, value=project_root, group='project_roots')

    return roots

