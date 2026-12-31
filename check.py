from devstack import catalog,lookup
d=catalog()
assert len(d)==342
for k in d:
 for q in ['/'+k+' some input','$devstack-'+k,k]:
  assert lookup(q,d)==[k],q
for q in ['','/unknown','/../dev','/build-other']:
 assert not lookup(q,d)
for q,k in [('malformed token','parser'),('right wrist','pose-detection'),('stale responses','fetch'),('lockfile peer constraints','dependency-debug'),('delivery guarantees','queue-design'),('startup latency','startup'),('repeated local hour','datetime'),('empty cart unit test','unit-test'),('hydration','hydration'),('game economy','game-economy'),('rollback staging','rollback'),('cursor pagination','pagination')]:
 assert k in lookup(q,d)[:3],(q,lookup(q,d))
print('1026 exact lookups, 4 rejection cases and 12 top-three searches passed')
from devstack import chain,signals
from bench import run
assert chain('/debug then /fix -> /test',d)==['debug','fix','test']
assert chain('先规划然后代码审查',d)==['plan','review']
assert chain('/test → /fix → /test',d)==['test','fix','test']
try:chain('/build then /no-such-action',d)
except ValueError:pass
else:raise AssertionError('unknown action accepted')
assert all(k in d for k,_ in signals())
assert max(run())==1
assert max(run('fresh.txt'))==1
from devstack import suggestions
assert lookup('review only, do not fix bug',d)==['review']
assert lookup('do not deploy',d)==[]
assert lookup('只审查，不要修复错误',d)==['review']
assert lookup('only plan, never publish',d)==['plan']
assert lookup('make it better',d)==[]
assert lookup('help',d)==[]
assert 'rollback' not in lookup('do not rollback, diagnose why the tests fail randomly',d)
assert 'debug' in suggestions('/debg',d)
try:chain('the game then /ship',d)
except ValueError as err:assert 'Ambiguous' in str(err)
else:raise AssertionError('Ambiguous command silently selected')
print('9 ambiguity, exclusions and typo checks passed')
assert max(run('project_queries.txt'))<=3

from pathlib import Path
for row in Path('examples.txt').read_text(encoding='utf8').splitlines():
    key,query=row.split('|',1)
    assert lookup(query,d)[:1]==[key],key
for query,key in [('design the main parts of a planner','architect'),('log who changed a setting','audit-log'),('try onboarding without coaching','usability'),('who changed this function','git-history'),('design a lesson screen','design'),('write tests for a game','test')]:
    assert lookup(query,d)[:1]==[key],query
print('All catalog examples and six contrast cases passed')
