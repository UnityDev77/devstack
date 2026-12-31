"""Copy the Devstack router to a project, without overwriting existing skills."""
from pathlib import Path
import argparse, tempfile, shutil

TARGETS = {'claude':'.claude', 'cursor':'.cursor','copilot':'.github',
           'gemini':'.gemini', 'opencode':'.opencode', 'codex':'.agents'}
SOURCE = Path(__file__).resolve().parent / 'skill' / 'devstack'

def install(tool, project, preview=False):
    project = Path(project).expanduser().resolve(strict=True)
    if not project.is_dir(): raise ValueError('Expected an existing project directory')
    folder = project / TARGETS[tool] / 'skills'
    dest = folder / 'devstack'
    if any(p.is_symlink() for p in (project / TARGETS[tool], folder, dest)):
        raise ValueError('Symlink in destination. Choose a regular project folder.')
    if not (SOURCE / 'SKILL.md').is_file(): raise ValueError('Missing skill folder. Extract the full package.')
    files = [p for p in SOURCE.rglob('*') if p.is_file() and '__pycache__' not in p.parts]
    if any(p.is_symlink() for p in SOURCE.rglob('*')): raise ValueError('Unexpected symlink in source')
    if dest.exists():
        if all((dest / p.relative_to(SOURCE)).is_file() and
               (dest / p.relative_to(SOURCE)).read_bytes()==p.read_bytes() for p in files):
            return 'Already present: '+str(dest)
        raise FileExistsError('Existing Devstack differs. Review it before replacing: '+str(dest))
    if preview: return 'Would create: '+str(dest)
    folder.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=folder) as staging:
        stage=Path(staging)/'devstack'
        shutil.copytree(SOURCE,stage,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
        stage.rename(dest)
    return 'Installed: '+str(dest)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('tool',choices=TARGETS)
    p.add_argument('project',type=Path)
    p.add_argument('--preview',action='store_true')
    args=p.parse_args()
    try: print(install(args.tool,args.project,args.preview))
    except (OSError,ValueError) as err:p.error(str(err))
