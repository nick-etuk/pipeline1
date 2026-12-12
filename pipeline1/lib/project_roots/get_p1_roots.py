from pipeline1.lib.logging import log
from pipeline1.lib.variables_in_path_names import expand_path

def get_p1_roots(project_registry: list[dict]) -> dict[str, str]:

    roots = {}
    for project in project_registry:
        project_id = project['projectId']

        if project.get('p1ProjectPath'):
            roots[project_id] = expand_path(project['p1ProjectPath'])
            continue
        
        if project.get('sourceCodeRoot'):
            roots[project_id] = expand_path(project['sourceCodeRoot'])
            continue
    
        if project.get('source_code_path'):
            roots[project_id] = expand_path(project['source_code_path'])
            continue
    
        log.warn(f"Project root could not be determined for {project['projectId']}")

    return roots
