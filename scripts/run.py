"""Offline Devstack runner. Uses only the standard library. Does not run project code."""
import argparse,ast,json,os,re,shutil,sqlite3,subprocess,sys,zipfile
from pathlib import Path
HERE=Path(__file__).resolve().parent
def load():
    return json.loads((HERE/'tasks.json').read_text(encoding='utf8'))
def probe():
    return {k:shutil.which(k) for k in {t for row in load().values() for t in row['tools']}}
def inspect_file(path,task):
    f=Path(path)
    if not f.is_file() or f.is_symlink():raise ValueError('Choose a regular file')
    if f.name.startswith('.env') or f.suffix in {'.pem','.key','.p12'}:raise ValueError('Choose a non-secret fixture')
    size=f.stat().st_size
    if size>32*1024**2:raise ValueError('Provide a smaller fixture under 32 MiB')
    result=dict(file=f.name,bytes=size,group=task['group'],verify=task['check'])
    if f.suffix in {'.zip','.sb3','.vbot'}:
        with zipfile.ZipFile(f) as z:
            names=z.namelist()
            result.update(entries=len(names),duplicates=len(names)-len(set(names)))
            if f.suffix=='.sb3':
                if z.getinfo('project.json').file_size>8*1024**2:raise ValueError('Project too large')
                targets=json.loads(z.read('project.json'))['targets']
                result['blocks']=sum(len(t['blocks']) for t in targets)
                result['events']=sum(b.get('opcode','').startswith('event_when') for t in targets for b in t['blocks'].values() if isinstance(b,dict))
                result['missing_assets']=sum(o['md5ext'] not in names for t in targets for o in t['costumes']+t['sounds'])
                if not result['blocks']:result['warning']='No program blocks. Interactive behavior unverified.'
        return result
    if f.suffix in {'.sqlite','.sqlite3','.db'}:
        db=sqlite3.connect(f.resolve().as_uri()+'?mode=ro&immutable=1',uri=True)
        try:result['table_count']=db.execute("SELECT count(*) FROM sqlite_master WHERE type='table'").fetchone()[0]
        finally:db.close()
        return result
    if size>8*1024**2:raise ValueError('Use a text sample under 8 MiB')
    text=f.read_text(encoding='utf8')
    result['lines']=len(text.splitlines())
    if f.suffix=='.py':
        tree=ast.parse(text)
        result['functions']=sum(isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)) for n in ast.walk(tree))
    if f.suffix=='.json':
        obj=json.loads(text)
        result['json_type']=type(obj).__name__
        if isinstance(obj,(dict,list)):result['items']=len(obj)
    if f.suffix in {'.html','.htm'}:
        from html.parser import HTMLParser
        class Tags(HTMLParser):
            def handle_starttag(self,tag,attrs):
                if tag in ['button','input','script','canvas']:result[tag]=result.get(tag,0)+1
        Tags().feed(text)
    terms=set(re.findall('[a-z]{4,}',task['action'].lower()+' '+task['check'].lower()))-set('with then this when their before after each that from'.split())
    result['candidate_lines']=[i for i,line in enumerate(text.splitlines(),1) if terms.intersection(re.findall('[a-z]{4,}',line.lower()))][:10]
    return result
def compare_files(before,after,task):
    """Compare observable counters only. No source lines or file contents in output."""
    left,right=Path(before),Path(after)
    if left.samefile(right):
        raise ValueError('Choose two separate snapshots')
    if left.suffix != right.suffix:
        raise ValueError('Compare files of the same type')
    a,b=(inspect_file(path,task) for path in (left,right))
    delta={k:b[k]-v for k,v in a.items() if type(v) is int and type(b.get(k)) is int and v!=b[k]}
    return dict(before=a,after=b,counter_changes=delta,
                interpretation='Counts alone cannot establish a behavior change.',
                boundary_test=task['probe'],expected=task['expected'],
                next_check=task['check'],on_failure=task['recovery'],status='unverified')

def steps(names,data):
    names=[k.removeprefix('/') for k in names]
    if not names or any(k not in data for k in names):raise ValueError('Missing or unknown step')
    return [{'name':k,'status':'pending','history':[]} for k in names]
def advance(run,status,evidence):
    s=next((s for s in run if s['status']!='verified'),None)
    if not s:raise ValueError('All steps already verified')
    if status not in ['blocked','verified'] or not evidence.strip():raise ValueError('Evidence required')
    s['status']=status
    s['history'].append({'status':status,'evidence':evidence.strip()})
class JsonParser(argparse.ArgumentParser):
    def error(self,message):
        print(json.dumps({'status':'error','error':message}))
        self.exit(2)

def main():
    parser=JsonParser(description=__doc__)
    parser.add_argument('mode',choices=['show','inspect','compare','start','blocked','verified','status','tools','suggest'])
    parser.add_argument('args',nargs='*')
    parser.add_argument('--state',type=Path,default=Path('devstack-progress.json'))
    opts=parser.parse_args()
    args=opts.args
    data=load()
    mode=opts.mode
    if mode=='tools':return probe()
    if mode=='suggest':
        import devstack
        return devstack.lookup(' '.join(args),devstack.catalog())
    if mode in ['show','inspect','compare']:
        if len(args)!={'show':1,'inspect':2,'compare':3}[mode]:
            raise ValueError('Expected '+dict(show='SKILL',inspect='SKILL FILE',compare='SKILL BEFORE AFTER')[mode])
        key=args[0].removeprefix('/')
        task=data[key]
        if mode=='show':return task
        if mode=='compare':return compare_files(args[1],args[2],task)
        return dict(boundary_test=task['probe'],expected=task['expected'],observation=inspect_file(args[1],task),next_check=task['check'],on_failure=task['recovery'],status='unverified')
    path=opts.state
    if mode=='start':
        run=steps(args,data)
        with path.open('x') as f:json.dump(run,f,indent=2)
    else:
        if path.is_symlink():raise ValueError('Use a regular state file')
        raw=path.read_bytes()
        run=json.loads(raw)
        if not isinstance(run,list) or not run or any(
            not isinstance(s,dict) or not isinstance(s.get('name'),str) or s['name'] not in data
            or s.get('status') not in ('pending','blocked','verified')
            or not isinstance(s.get('history'),list) for s in run):
            raise ValueError('Invalid state')
        if mode!='status':
            advance(run,mode,' '.join(args))
            tmp=path.with_name(path.name+'.new')
            with tmp.open('x') as f:json.dump(run,f,indent=2)
            if path.read_bytes()!=raw:raise ValueError('State changed. Inspect both copies.')
            os.replace(tmp,path)
    current=next((s for s in run if s['status']!='verified'),None)
    return {'steps':run,'next':data[current['name']] if current else None}
if __name__=='__main__':
    try:print(json.dumps(main(),indent=2,ensure_ascii=False))
    except (OSError,KeyError,IndexError,ValueError,SyntaxError,zipfile.BadZipFile,sqlite3.Error) as e:
        print(json.dumps({'status':'error','error':str(e)},ensure_ascii=False))
        sys.exit(1)
