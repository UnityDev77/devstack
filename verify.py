"""Verify a clean checkout and compare all packaged procedures."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import zipfile

if not __debug__:
    raise SystemExit('Run without -O to enable assertions')
root = Path(__file__).resolve().parent

def run(*args, cwd=root):
    return subprocess.check_output([sys.executable, *args], cwd=cwd, text=True)

print(run('build.py'), end='')
package = root / 'dist/devstack-1.5.1-chatgpt.zip'
first = package.read_bytes()
run('build.py')
assert first == package.read_bytes(), 'Repeated builds differ'
print(run('check.py'), end='')
with tempfile.TemporaryDirectory() as temp:
    folder = Path(temp)
    with zipfile.ZipFile(package) as z:
        assert z.testzip() is None and len(set(z.namelist())) == 30
        z.extractall(folder)
    tasks = json.loads((folder / 'scripts/tasks.json').read_text())
    assert len(tasks) == 342
    assert len({t['probe'] for t in tasks.values()}) == 342
    for name, task in tasks.items():
        local = root / '.agents/skills' / ('devstack-' + name) / 'SKILL.md'
        body = local.read_text().split('\n---\n', 1)[1].strip()
        ref = (folder / 'references' / (task['group'] + '.md')).read_text()
        assert task['probe'] in body and task['expected'] in body, name
        assert body in ref and task['example'] in body, name

    def cli(*args):
        return json.loads(run('scripts/run.py', *args, cwd=folder))

    assert cli('suggest', 'tests fail randomly')[0] == 'flake'
    assert cli('inspect', 'python', 'scripts/run.py')['observation']['functions'] > 0
    (folder/'before.py').write_text('x = 0\n')
    (folder/'after.py').write_text('def f(): return 1\n')
    diff=cli('compare','/python','before.py','after.py')
    assert diff['counter_changes']['functions']==1 and diff['status']=='unverified'
    assert diff['expected']==tasks['python']['expected']
    for args in [('compare','python','before.py','before.py'),('inspect','python')]:
        error=subprocess.run([sys.executable,'scripts/run.py',*args],cwd=folder,capture_output=True,text=True)
        assert error.returncode==1 and json.loads(error.stdout)['status']=='error'
    for args in [('unknown',),('show','python','--bad-option')]:
        err=subprocess.run([sys.executable,'scripts/run.py',*args],cwd=folder,capture_output=True,text=True)
        assert err.returncode==2 and json.loads(err.stdout)['status']=='error'
    for value in [[None],[{'name':'debug','status':'verified'}],[{'name':[] }]]:
        bad=folder/'bad.json'
        bad.write_text(json.dumps(value))
        err=subprocess.run([sys.executable,'scripts/run.py','status','--state','bad.json'],cwd=folder,capture_output=True,text=True)
        assert err.returncode==1 and json.loads(err.stdout)['status']=='error'
        assert json.loads(bad.read_text())==value
    assert cli('start', 'debug', 'fix')['steps'][0]['status'] == 'pending'
    assert cli('blocked', 'Missing sample')['steps'][0]['status'] == 'blocked'
    assert cli('verified', 'Reproduced with a fixture')['next'] == tasks['fix']
    assert len(cli('status')['steps'][0]['history']) == 2
print('PASS: reproducible archive, 342 paired workflows and isolated runner checks')
