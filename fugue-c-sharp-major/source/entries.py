from lib import *
import re
# Bach's subject directly from the kern file, bars 1-3 soprano
sub=[];pos_=0;R=open('../wtc1f03.krn').read().split('\n');bar=0
for l in R:
    m=re.match(r'=(\d+)',l)
    if m: bar=int(m[1]);continue
    if l[:1] in '!*' or not bar: continue
    c=l.split('\t')[-1]
    if c=='.' or 'r' in c: continue
    n=re.search(r'(\d+)([a-g]+)(#*)',c);sub.append(('cdefgab'.index(n[2][0])+7*(3+len(n[2])),12*(4+len(n[2]))+PC[n[2][0]]+len(n[3]),16//int(n[1])))
    if len(sub)==16: break
print('Bach subject midi',[x[1] for x in sub],'dur',[x[2] for x in sub])
V,b,e=load()
key={0:'C#',7:'G#',2:'D#',9:'A#',4:'E#',5:'F#'}
for v in V:
    q=V[v]
    for i in range(len(q)-15):
        w=q[i:i+16]
        if [n.dur for n in w[:15]]!=[x[2] for x in sub[:15]]: continue
        ds=[n.d-w[1].d for n in w];dd=[x[0]-sub[1][0] for x in sub]
        mism=[k for k in range(16) if ds[k]!=dd[k]]
        if len(mism)>2: continue
        se=[k for k in range(16) if (w[k].m-w[1].m)!=(sub[k][1]-sub[1][1])]
        print(pos(w[0].on),v,'first',w[0],'transp',(w[1].m+1-sub[1][1])%12,'diatonic mismatch at',mism,'| chromatic (mode) differences at',se)
