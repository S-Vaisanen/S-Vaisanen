import sys
from lib import *
V,bars,err=load(sys.argv[1] if len(sys.argv)>1 else 'score.txt'); print('bars',bars,'errors',err)
T=bars*16
at={v:[None]*T for v in V}
for v in V:
    for n in V[v]:
        for t in range(n.on,n.on+n.dur): at[v][t]=n
pairs=[('S','A'),('A','B'),('S','B')]
iv=lambda a,b:abs(a.m-b.m)
print('== parallels');
for a,b in pairs:
    for name,ts in(('adj',None),('8th',range(0,T,2)),('beat',range(0,T,4))):
        if ts is None: ts=[t for t in range(T) if any(at[x][t] and at[x][t].on==t for x in(a,b))]
        p=None
        for t in ts:
            x,y=at[a][t],at[b][t]
            if x and y:
                if p and p[0] and p[1]:
                    i,j=iv(*p)%12,iv(x,y)%12
                    if i==j and i in(0,7) and p[0].m!=x.m and p[1].m!=y.m: print(f' {name} {a}{b} P{ {0:8,7:5}[i]} {pos(pt)}->{pos(t)} {p[0]}/{p[1]} -> {x}/{y}')
                p=(x,y);pt=t
            else:p=None
print('== hidden outer (S leaps)')
p=None
for t in range(T):
    x,y=at['S'][t],at['B'][t]
    if x and y:
        if p and x.on==t and y.on==t and (x.m-p[0].m)*(y.m-p[1].m)>0 and iv(x,y)%12 in(0,7) and abs(x.d-p[0].d)>1: print(' ',pos(t),p,'->',(x,y))
        p=(x,y)
    else:p=None
print('== crossing/unison')
for a,b in pairs:
    for t in range(T):
        x,y=at[a][t],at[b][t]
        if x and y and (x.on==t or y.on==t) and x.m<=y.m: print(' ',a+b,pos(t),x,y)
print('== melodic')
for v in V:
    q=V[v]
    for i in range(1,len(q)):
        p,n=q[i-1],q[i]
        if p.on+p.dur!=n.on: continue
        s=abs(n.m-p.m);d=abs(n.d-p.d)
        aug= (d,s) in((1,3),(3,6),(2,5),(4,8),(6,11),(5,10)) or s in(10,11) or s>12
        if aug: print(' ',v,pos(n.on),p,'->',n)
print('== range',{v:(min(V[v],key=lambda n:n.m).nm,max(V[v],key=lambda n:n.m).nm) for v in V})
CH=[{0,4,7},{0,3,7},{0,3,6},{0,4,7,10},{0,3,7,10},{0,3,6,10},{0,3,6,9},{0,4,7,11}]
print('== non-chord on 8ths (beat flagged *)')
for t in range(0,T,2):
    ns=[at[v][t] for v in 'SAB']; pcs={n.m%12 for n in ns if n}
    if len(pcs)<2: continue
    if not any({(p-r)%12 for p in pcs}<=c for r in range(12) for c in CH):
        print(' ','*' if t%4==0 else ' ',pos(t),' '.join((str(n)+('~' if n.on<t else '')) if n else '-' for n in ns),'  next',' '.join(str(at[v][t+1]) for v in 'SAB'), '|',' '.join(str(at[v][min(T-1,t+2)]) for v in 'SAB'))
print('== two-hand reach')
bad=[]
for t in range(T):
    s,a,b=(at[v][t] for v in 'SAB')
    if s and a and b:
        r=s.m-a.m; l=a.m-b.m
        if r>12 and l>12: print(' ',pos(t),s,a,b,r,l, 'attack' if a.on==t else 'held')
