# compare with BWV 848: accompanying material only (subject entries excluded); intervals (semitones)+rhythm n-grams
import re
from lib import *
from fractions import Fraction as F
def kern(f):
    rows=[l.rstrip('\n').split('\t') for l in open(f)]
    nsp=None;vo={};bar=0;res={0:[],1:[],2:[]};pos=F(0);nx=[]
    owner=None
    for r in rows:
        if r[0].startswith('!!'):continue
        if r[0].startswith('**'): owner=[0,1,2];nx=[F(0)]*3;continue
        if r[0].startswith('*'):
            if any(c in('*^','*v') for c in r):
                no=[];i=0
                while i<len(r):
                    if r[i]=='*^': no+= [owner[i],owner[i]]
                    elif r[i]=='*v':
                        if not(i>0 and r[i-1]=='*v'): no.append(owner[i])
                    else: no.append(owner[i])
                    i+=1
                owner=no; nx=[pos]*len(owner)
            continue
        if r[0].startswith('=') or r[0].startswith('!'):continue
        for i,c in enumerate(r):
            if c=='.':continue
            c0=c.split()[0];m=re.search(r'(\d+)(\.*)',c0)
            if not m: continue
            d=F(16,int(m[1])); d=d*F(3,2) if m[2] else d
            if 'r' not in c0:
                n=re.search(r'([A-Ga-g]+)([#n-]*)',c0);L=n[1];o=4+len(L)-1 if L[0].islower() else 4-len(L)
                p=12*(o+1)+PC[L[0].lower()]+n[2].count('#')-n[2].count('-')
                if ']' in c0 or '_' in c0:
                    if res[owner[i]]: a=res[owner[i]][-1]; res[owner[i]][-1]=(a[0],a[1],a[2]+d)
                else: res[owner[i]].append((pos,p,d))
            nx[i]=pos+d
        pos=min(nx) if nx else pos
    return res
Bk=kern('../wtc1f03.krn'); print('Bach notes',{k:len(v) for k,v in Bk.items()})
SUBR=[2,1,1,1,1,2,2,2,1,1,2,2,2,2,2,2]
def strip(seq):  # split at subject entries
    d=[x[2] for x in seq]; out=[];cur=[];i=0;k=0
    while i<len(seq):
        if d[i:i+15]==SUBR[:15] and seq[i+1][1]-seq[i+2][1] in(1,2) and seq[i+5][1]-seq[i+4][1]>=5: out.append(cur);cur=[];i+=16;k+=1
        else: cur.append(seq[i]);i+=1
    out.append(cur);return out,k
V,b,e=load()
mine={v:[(n.on,n.m+1,n.dur) for n in V[v]] for v in V}
bs=[];ms=[]
for v in Bk: 
    s,k=strip(Bk[v]);bs+=s;print('Bach voice',v,'entries',k)
for v in mine:
    s,k=strip(mine[v]);ms+=s;print('mine',v,'entries',k)
def grams(segs,n,rh=True):
    g={}
    for s in segs:
        for i in range(len(s)-n):
            key=tuple((s[i+j+1][1]-s[i+j][1],s[i+j][2] if rh else 0) for j in range(n))
            g.setdefault(key,[]).append(s[i][0])
    return g
for n in (4,6,8,10,12):
    for rh in(True,False):
        A,Bb=grams(ms,n,rh),grams(bs,n,rh); c=set(A)&set(Bb); tot=sum(map(len,A.values()))
        print(n,'interval'+('+rhythm' if rh else ''),'shared types',len(c),'positions %d/%d'%(sum(len(A[k]) for k in c),tot),[(pos(int(A[k][0])),[x[0] for x in k]) for k in list(c)[:4]] if n>=8 else '')
print('self repetition (n=16 interval+rhythm):')
A=grams(ms,16); print(sum(1 for v in A.values() if len(v)>1),[ [pos(int(x)) for x in v] for v in A.values() if len(v)>1][:12])
