from lib import *
import collections
V,b,e=load();T=b*16
at={v:[None]*T for v in V};ix={}
for v in V:
    for i,n in enumerate(V[v]):
        ix[id(n)]=(v,i)
        for t in range(n.on,n.on+n.dur): at[v][t]=n
CH=[{0,4,7},{0,3,7},{0,3,6},{0,4,7,10},{0,3,7,10},{0,3,6,10},{0,3,6,9},{0,4,7,11}]
def nb(n):
    v,i=ix[id(n)];q=V[v];p=q[i-1] if i and q[i-1].on+q[i-1].dur==n.on else None;x=q[i+1] if i+1<len(q) and q[i+1].on==n.on+n.dur else None
    return p,x
def kind(n,t):
    p,x=nb(n); si=p and abs(p.d-n.d)==1; rp=p and p.m==n.m; so=x and abs(x.d-n.d)==1
    if n.on<t and so and x.d<n.d and t%4==0: return 'suspension'
    if si and so: return 'passing/neighbour'
    if rp and so: return 'repeated-prep'
    if n.on<t and so: return 'held, step out'
    if so: return 'appoggiatura (leap in, step out)'
    if si: return 'échappée/anticipation (step in, leap out)'
    return None
C=collections.Counter();bad=[]
for t in range(T):
    ns=[at[v][t] for v in 'SAB']
    if not any(n and n.on==t for n in ns): continue
    for i,j in((0,1),(1,2),(0,2)):
        x,y=ns[i],ns[j]
        if not(x and y) or not(x.on==t or y.on==t): continue
        if (x.m-y.m)%12 not in(1,2,6,10,11): continue
        k=[q for q in(kind(x,t),kind(y,t)) if q]
        good=[q for q in k if not q.startswith(('app','éch'))]
        pcs={n.m%12 for n in ns if n}; chord=any({(p-r)%12 for p in pcs}<=c for r in range(12) for c in CH)
        if good: C[good[0]]+=1
        elif chord: C['member of a seventh/diminished chord']+=1
        elif k: C[k[0]]+=1; bad.append((pos(t),k[0],[str(n) for n in ns]))
        else: C['UNEXPLAINED']+=1; bad.append((pos(t),'UNEXPLAINED',[str(n) for n in ns]))
print(dict(C)); [print(' ',*x) for x in bad]
