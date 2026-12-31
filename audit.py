"""Evaluate independent workflow retrieval from procedure text without command names."""
from devstack import catalog,lookup
from pathlib import Path
import csv
def audit():
    data=catalog()
    rows=[]
    assert len(data)==342
    for key,text in sorted(data.items()):
        proc=text.split('## Procedure\n\n')[1].split('\n\n')[0]
        assert len(proc.splitlines())>=3
        # Only the existing title, task description, acceptance check and signals are indexed.
        result=lookup(proc,data)
        rank=result.index(key)+1 if key in result else None
        rows.append([key,rank or 'miss',*result])
    with (Path(__file__).parent/'retrieval.csv').open('w',newline='') as stream:
        csv.writer(stream).writerows([['expected','rank','first','second','third','fourth','fifth'],*rows])
    print(len(rows),'procedure searches:',sum(r[1]==1 for r in rows),'first,',sum(r[1]!='miss' for r in rows),'top 5')
if __name__=='__main__':audit()
