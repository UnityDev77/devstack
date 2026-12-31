from devstack import catalog,lookup
from pathlib import Path
def run(filename='requests.txt'):
 data=catalog()
 cases=Path(__file__).with_name(filename).read_text().splitlines()
 ranks=[]
 for line in cases:
  goal,q=line.split('|')
  hits=lookup(q,data)
  ranks.append(hits.index(goal)+1 if goal in hits else 99)
  if ranks[-1]!=1:print(goal,hits[:3])
 print(len(cases),'cases. First:',ranks.count(1),'Top three:',sum(i<=3 for i in ranks))
 return ranks
if __name__=='__main__':run()
