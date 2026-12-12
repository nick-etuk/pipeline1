from pathlib import Path
from pipeline1.lib.logging import log


def get_step_dir(project_id: str, p1_path: str) -> str:
    if project_id == 'core':
        return p1_path

    step_dir = Path(p1_path) / 'steps'
    if not step_dir.exists() or not step_dir.is_dir():
        step_dir = Path(p1_path)

        if not step_dir.exists() or not step_dir.is_dir():
            log.warn(f"get_step_dir: project path {p1_path}: step directory {step_dir} not found.")
            return ''

    return str(step_dir)
