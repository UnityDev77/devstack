"""Offline workflow finder. Use --chain for explicit multi-step requests."""
from pathlib import Path
from collections import Counter
from functools import lru_cache
import math,re,sys,difflib
HERE=Path(__file__).resolve().parent
ROOT=HERE/'.agents/skills'
def catalog():
    return {p.parent.name.removeprefix('devstack-'):p.read_text() for p in ROOT.glob('devstack-*/SKILL.md')}
STOP=set('a the an to my i on of in for how do with is and it this by me we go when can you'.split())
def stem(w):
    if len(w)<5:return w
    if w.endswith('ies'):return w[:-3]+'y'
    if w.endswith('sses'):return w[:-2]
    w=re.sub(r"(?<!s)s$","",w)
    w=re.sub(r"(ing|ed)$","",w)
    return w.removesuffix("e") if len(w)>4 else w
def words(text):
    return {stem(w) for w in set(re.findall('[a-z0-9]+',text.lower()))-STOP}
def signals():
    for line in (HERE/'signals.txt').read_text().splitlines():
        key,phrases=line.lower().split('|')
        yield key,phrases.split(',')
@lru_cache(maxsize=2)
def index(items):
    examples=dict(line.split('|',1) for line in (HERE/'examples.txt').read_text().splitlines())
    fields={}
    counts=Counter()
    for name,text in items:
        action=text.splitlines()[2].split('. ',1)[1]
        check=text.split('Acceptance check — ')[1].split('. Record')[0]
        fields[name]=(words(name),words(action),words(check),words(examples[name]))
        counts.update(set.union(*fields[name]))
    return fields,{w:math.log((1+len(items))/n) for w,n in counts.items()}
def intent(q):
    # Conservative clause handling for search. No permission is inferred from a hit.
    q=re.sub(r"\b(?:do not|don't|never|without|avoid)\s+(?:fix(?:ing)?|edit(?:ing)?|deploy(?:ing)?|publish(?:ing)?|ship(?:ping)?|rollback|roll back|chang(?:e|ing)|delet(?:e|ing))\b[^,.;\n]*?(?=\s+(?:just|only|instead|but)\b|[,.;\n]|$)",' ',q)
    q=re.sub(r'(?:不要|禁止)(?:修改|修复|部署|发布|回滚)[^，。；]*',' ',q)
    if re.search(r'\breview only\b|\bonly review\b|只审查',q):return 'review'
    if re.search(r'\bplan only\b|\bonly plan\b|只做计划',q):return 'plan'
    return q.strip(' ,.;，。')
def suggestions(q,data):
    return difflib.get_close_matches(q.strip().lower().lstrip('/$').removeprefix('devstack-'),data,n=3,cutoff=.65)
def ranked(q,data):
    q=q.strip().lower()
    if not q:return []
    if q.startswith(('/','$')):
        k=q.split()[0][1:].removeprefix('devstack-')
        return [(k,1)] if k in data else []
    q=intent(q)
    if not q or q in {'help','make it better','improve','make em better','make them better','better','please help'}:return []
    if q in data:return [(q,1)]
    fields,idf=index(tuple(data.items()))
    query=words(q)
    scores=Counter()
    verbose=len(query)>9
    for k,parts in fields.items():
        scores[k]=sum(weight*idf[w] for part,weight in zip(parts,(1.25,1,1,.8) if verbose else (3,1,.8,1.3)) for w in part & query)
    for k,phrases in signals():
        for phrase in phrases:
            tokens=words(phrase)
            if (phrase in q if not phrase.isascii() else re.search(r"\b"+re.escape(phrase)+r"\b",q)) or (len(tokens)>1 and tokens<=query and phrase!="right to left"):
                scores[k]+=(6 if verbose else 40)+4*len(tokens)
                break
    return sorted(((k,v) for k,v in scores.items() if v>0),key=lambda p:(-p[1],p[0]))[:5]
def lookup(q,data):
    return [key for key,_ in ranked(q,data)]
def chain(q,data):
    result=[]
    for clause in re.split(r'\s*(?:->|→|;|\bthen\b|然后)\s*',q,flags=re.I):
        candidates=ranked(clause,data)
        hits=[key for key,_ in candidates]
        if not hits:raise ValueError('Unmatched step: '+clause)
        if len(hits)>1 and len(words(clause))==1 and sum(bool(words(clause)&words(k)) for k in data)>1:
            raise ValueError('Ambiguous domain. Choose a specific command from: '+', '.join(hits))
        if len(hits)>1 and math.isclose(candidates[0][1],candidates[1][1]):
            raise ValueError('Ambiguous step. Choose an explicit command from: '+', '.join(hits))
        result.append(hits[0])
    return result
if __name__=='__main__':
    d=catalog()
    args=sys.argv[1:]
    multi=args[:1]==['--chain']
    try:hits=chain(' '.join(args[1:]),d) if multi else lookup(' '.join(args),d)
    except ValueError as exc:sys.exit(str(exc))
    if not hits:
        similar=suggestions(' '.join(args),d) if args and args[0].startswith(('/','$')) else []
        if similar:sys.exit('Unknown command. Did you mean '+', '.join('/'+k for k in similar)+'?')
        sys.exit('Specify a goal or symptom. Try /dev, /build or /review.')
    if multi or len(hits)==1:print('\n'.join(d[k] for k in hits))
    else:
        for k in hits:print('/'+k,d[k].splitlines()[2].split('. ',1)[-1].rstrip('"'))
