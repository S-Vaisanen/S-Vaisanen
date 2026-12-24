import re
PC={'c':0,'d':2,'e':4,'f':5,'g':7,'a':9,'b':11}
class N:
    __slots__=('step','alt','oct','on','dur','v','pieces')
    def __init__(s,step,alt,oct,on,dur,v): s.step,s.alt,s.oct,s.on,s.dur,s.v=step,alt,oct,on,dur,v; s.pieces=[(on,dur)]
    @property
    def m(s): return 12*(s.oct+1)+PC[s.step]+s.alt
    @property
    def d(s): return 7*s.oct+'cdefgab'.index(s.step)
    @property
    def nm(s): return s.step+{0:'',1:'#',-1:'b'}[s.alt]+str(s.oct)
    def __repr__(s): return s.nm
def pos(t): return f"{t//16+1}.{t%16//4+1}"+('' if t%4==0 else '+%d'%(t%4))
def load(fn='score.txt'):
    V={'S':[],'A':[],'B':[]};bar=0;tied={v:None for v in V};err=[]
    for l in open(fn):
        l=l.strip()
        if not l or l[0]=='#':continue
        if l.isdigit(): 
            assert int(l)==bar+1,l; bar=int(l);continue
        v,*tk=l.split();t=(bar-1)*16
        for k in tk:
            m=re.fullmatch(r'(r|([a-g])(#|b)?(\d))(?::(\d+))?(~)?',k); assert m,(bar,k)
            d=int(m[5] or 1)
            if m[1]=='r': tied[v]=None
            else:
                n=N(m[2],{'#':1,'b':-1,None:0}[m[3]],int(m[4]),t,d,v)
                if tied[v]:
                    p=tied[v]
                    if p.m!=n.m: err.append((bar,v,'bad tie',p,n)); V[v].append(n)
                    else: p.dur+=d;p.pieces.append((t,d));n=p
                else: V[v].append(n)
                tied[v]=n if m[6] else None
            t+=d
        if t!=bar*16: err.append((bar,v,'sum',t-(bar-1)*16))
    return V,bar,err
