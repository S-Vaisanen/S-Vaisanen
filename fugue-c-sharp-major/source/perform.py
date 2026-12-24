import numpy as np, struct
from lib import *
V,bars,err=load()
ENT=[('A',1),('S',3),('B',7),('A',12),('B',17),('S',20),('S',26),('B',30),('S',30.5),('B',37),('S',41),('A',41.5),('B',45),('S',45.5),('S',48)]
def ent_on(b): # pickup onset: beat 2.5 of bar b; .5 => one beat later
    f=int(b); return (f-1)*16+6+(4 if b!=f else 0)
DY=[(1,-4),(3,-2),(7,2),(9,1),(12,2),(14,-5),(15.5,-3),(17,0),(20,3),(23,5),(24,0),(26,1),(27.9,0),(28,-9),(30,-4),(30.7,0),(32,2),(33.2,5),(35,2),(37.5,7),(39,1),(41,4),(43,-2),(45.2,6),(47,3),(47.5,-2),(48.5,3),(50,7),(51,4),(52,4)]
dyn=lambda t: np.interp(t/16+1,[a for a,_ in DY],[b for _,b in DY])
SLOW={22*4+3:1.045,23*4:1.015,27*4:1.01,29*4+1:1.025,35*4+3:1.02,36*4+1:1.04,46*4+1:1.01,47*4+1:1.015,48*4+2:1.03,48*4+3:1.07,49*4:1.03,49*4+1:1.03,49*4+2:1.08,49*4+3:1.19}
BPM=100.
beat=[60/BPM*SLOW.get(b,1.) for b in range(bars*4)]
cum=np.concatenate([[0],np.cumsum(beat)])
def sec(t): b=min(int(t//4),bars*4-1); return cum[b]+(t/4-b)*beat[b]
allon={}
for v in V:
    for n in V[v]: allon.setdefault(n.m,[]).append(n.on)
ev=[]  # (on16,off16,midi,vel,voice)
base={'S':70,'A':60,'B':65}
subj={v:[(ent_on(b),ent_on(b)+34) for w,b in ENT if w==v] for v in V}
for v in V:
    q=V[v]
    for i,n in enumerate(q):
        nx=q[i+1] if i+1<len(q) else None; pv=q[i-1] if i else None
        vel=base[v]+dyn(n.on)
        ins=[a for a,b in subj[v] if a<=n.on<b]
        if ins:
            vel+=8 if n.on-ins[0]<10 else 4
        elif any(a<=n.on<b for w in V if w!=v for a,b in subj[w]): vel-=3
        p=n.on%16; vel+= 3 if p==0 else 1.5 if p==8 else .5 if p%4==0 else -1 if p%2==0 else -3
        if n.dur>=4: vel+=3                     # long notes must sing through their decay
        if pv: vel+=np.clip((n.m-pv.m)*.35,-2.5,2.5)
        if nx and nx.m<n.m and pv and pv.m<n.m: vel+=1.2  # melodic peak
        # articulation
        gap=nx and nx.on==n.on+n.dur; lp=abs(nx.m-n.m) if gap else 0
        if n.dur==1: r=.98 if lp<=4 else .86
        elif n.dur==2: r=.90 if lp<=2 else .70
        elif n.dur==3: r=.95
        elif n.dur<=6: r=.96 if lp<=2 else .90
        else: r=.97
        if gap and nx.m==n.m: r=min(r,.80)
        off=n.on+n.dur*r
        for o in allon[n.m]:                    # same key re-struck by another voice
            if n.on<o<off+.15: off=min(off,o-.15)
        if n.on==(bars-1)*16: off=n.on+16
        if n.on==22*16+12:                      # cadential trill, upper auxiliary first
            for k in range(6): ev.append((n.on+k*.5,n.on+k*.5+.5,n.m+1+(1 if k%2==0 else 0),int(round(vel-1-k*.6)),v))
            continue
        ev.append((n.on,off,n.m+1,int(round(np.clip(vel,30,100))),v))
o=(bars-1)*16; ev+= [(o,o+16,68,60,'A'),(o,o+16,49,64,'B')]
ev.sort()
def vlq(x):
    b=[x&127];x>>=7
    while x: b.append(x&127|128);x>>=7
    return bytes(b[::-1])
def midi(fn):
    TP=480; tk=lambda t:int(round(t*TP/4)); tr=[]
    def pack(e):
        e.sort(key=lambda x:(x[0],x[1]));t=0;d=b''
        for a,_,b in e: d+=vlq(a-t)+b;t=a
        d+=b'\x00\xff\x2f\x00'; return b'MTrk'+struct.pack('>I',len(d))+d
    nm=lambda s:b'\xff\x03'+vlq(len(s.encode()))+s.encode()
    e=[(0,0,nm('Fugue in C-sharp Major')),(0,0,b'\xff\x58\x04\x04\x02\x18\x08'),(0,0,b'\xff\x59\x02\x07\x00')];l=None
    for b in range(bars*4):
        u=int(round(beat[b]*1e6))
        if u!=l: e.append((b*TP,1,b'\xff\x51\x03'+struct.pack('>I',u)[1:]));l=u
    tr.append(pack(e))
    for c,(v,name) in enumerate((('S','Soprano'),('A','Alto'),('B','Bass'))):
        e=[(0,0,nm(name)),(0,0,bytes([0xC0|c,0]))]
        for a,b,m,vel,w in ev:
            if w==v: e+= [(tk(a),2,bytes([0x90|c,m,vel])),(tk(b),1,bytes([0x80|c,m,64]))]
        tr.append(pack(e))
    open(fn,'wb').write(b'MThd'+struct.pack('>IHHH',6,1,len(tr),TP)+b''.join(tr))
if __name__=='__main__':
    midi('fugue.mid'); vs=[e[3] for e in ev]; print('notes',len(ev),'vel',min(vs),max(vs),'dur',cum[-1])
