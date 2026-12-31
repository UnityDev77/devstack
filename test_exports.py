"""Exercise a freshly extracted distribution in temporary projects."""
from pathlib import Path
import json, re, sys, subprocess, tempfile, zipfile
from export import export, DIST
from install import TARGETS

if not __debug__:raise SystemExit('Enable assertions')
export()
with tempfile.TemporaryDirectory() as temp:
    root=Path(temp)
    with zipfile.ZipFile(DIST/'devstack-1.5.1-multi-ai.zip') as z:
        assert z.testzip() is None
        z.extractall(root)
    pack=root/'devstack'
    src=pack/'skill/devstack'
    tasks=json.loads((src/'scripts/tasks.json').read_text(encoding='utf8'))
    guides=list((pack/'chat').glob('*.md'))
    names=[key for g in guides for key in re.findall(r'^## /([a-z0-9-]+)$',g.read_text(encoding='utf8'),re.M)]
    assert len(guides)==24 and len(names)==342 and set(names)==set(tasks)
    def check_copy(dest):
        for f in src.rglob('*'):
            if f.is_file():assert f.read_bytes()==(dest/f.relative_to(src)).read_bytes()
        out=subprocess.check_output([sys.executable,str(dest/'scripts/run.py'),'suggest','tests fail randomly'],cwd=root)
        assert json.loads(out)[0]=='flake'
    with zipfile.ZipFile(pack/'devstack-1.5.1-claude.zip') as z:
        assert 'devstack/SKILL.md' in z.namelist() and len(z.namelist())==30
        z.extractall(root/'claude-chat')
    check_copy(root/'claude-chat/devstack')
    check_copy(pack/'claude-plugin/skills/devstack')
    for key,prefix in TARGETS.items():
        project=root/('sample project '+key)
        project.mkdir()
        dest=project/prefix/'skills/devstack'
        cmd=[sys.executable,str(pack/'install.py'),key,str(project)]
        def call(*args):
            return subprocess.run(cmd+list(args),cwd=root,capture_output=True,text=True)
        assert call('--preview').returncode==0 and not dest.exists()
        assert call().returncode==0
        check_copy(dest)
        assert 'Already present' in call().stdout
        file=dest/'SKILL.md'
        file.write_text('local customization')
        assert call().returncode!=0 and file.read_text()=='local customization'
        print(key,'PASS')
    print(len(names),'unique chat workflows verified')
