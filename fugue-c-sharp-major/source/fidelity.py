# performed notes against score.txt (not against the performance plan)
from perform import *
V2,_,_=load(); ok=True
for v in V2:
    p=sorted((e[0],e[2],e[1]) for e in ev if e[4]==v); tr=[x for x in p if v=='S' and 363.9<x[0]<366.9]
    p=[x for x in p if x not in tr]
    s=sorted([(n.on,n.m+1) for n in V2[v] if not(v=='S' and n.on==364)]+([(800,68)] if v=='A' else [(800,49)] if v=='B' else []))
    bad=[(a,b) for a,b in zip(p,s) if a[1]!=b[1] or abs(a[0]-b[0])>(.45 if b[0]==800 else .12)]
    ok&=len(p)==len(s) and not bad; print(v,len(p),'score',len(s),'mismatch',len(bad),'trill notes',len(tr))
print('FAITHFUL' if ok else 'NOT FAITHFUL','max voice spread ms %.0f'%max(abs(e[0]-round(e[0]))*sl[min(N16-1,int(e[0]))]*1000 for e in ev if e[0]<799 and not 363.9<e[0]<366.9))
