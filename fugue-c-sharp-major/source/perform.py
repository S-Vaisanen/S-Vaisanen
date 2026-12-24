import numpy as np, struct
from lib import *
V,bars,err=load()
ENT=[('A',1),('S',3),('B',7),('A',12),('B',17),('S',20),('S',26),('B',30),('S',30.5),('B',37),('S',41),('A',41.5),('B',45),('S',45.5),('S',48)]
def ent_on(b): # pickup onset: beat 2.5 of bar b; .5 => one beat later
    f=int(b); return (f-1)*16+6+(4 if b!=f else 0)
DY=[(1,-4),(3,-2),(7,2),(9,1),(12,2),(14,-5),(15.5,-3),(17,0),(20,3),(23,5),(24,0),(26,1),(27.9,0),(28,-9),(30,-4),(30.7,0),(32,2),(33.2,5),(35,2),(37.5,7),(39,1),(41,4),(43,-2),(45.2,6),(47,3),(47.5,-2),(48.5,3),(50,7),(51,4),(52,4)]
dyn=lambda t: np.interp(t/16+1,[a for a,_ in DY],[b for _,b in DY])
BPM=90.   # basic pulse; rubato below is written at sixteenth-note resolution, shared by all voices
at_=lambda bar,sx=0:(bar-1)*16+sx
# phrase starts, and how far the preceding phrase relaxes into them (fraction of note length)
PH=[(at_(1,6),0),(at_(3,6),.03),(at_(5),.02),(at_(7,6),.045),(at_(9),.02),(at_(12,6),.045),(at_(14),.03),(at_(17,6),.05),(at_(19),.02),(at_(20,6),.045),
    (at_(22),.02),(at_(24),.13),(at_(26,6),.045),(at_(28),.06),(at_(30,6),.075),(at_(32),.03),(at_(35),.03),(at_(37,6),.11),(at_(39),.03),(at_(41,6),.06),
    (at_(43),.06),(at_(45,6),.06),(at_(47),.05),(at_(48,6),.08),(at_(50),.13),(at_(51),.34)]
# long-range pace: sequences press on, lyrical and weighty passages take their time (1 = basic pulse)
PACE=[(1,.985),(3,1.),(7,1.01),(9,1.015),(12.4,1.),(14,1.005),(16.5,1.02),(20,1.01),(22,1.),(24.2,.975),(26.4,1.),(27.9,.995),(28.3,.965),(30.3,.98),
      (32,1.01),(34,1.035),(35.5,1.02),(37.4,.98),(39,1.005),(40.8,1.025),(43.1,.975),(44,1.02),(45.4,.985),(47.2,.96),(48.4,.965),(50,.95),(52,.94)]
N16=bars*16; q=np.arange(N16); mul=1/np.interp(q/16+1,[x for x,_ in PACE],[y for _,y in PACE])
for (p0,_),(p1,dep) in zip(PH,PH[1:]):
    n=p1-p0; x=(np.arange(n)+.5)/n; amp=.042 if n>=24 else .028
    mul[p0:p1]*=1+amp*((2*x-1)**2-1/3)                 # ease in, flow, relax
    k=min(n,12 if dep>=.1 else 7); u=(np.arange(k)+1)/k; mul[p1-k:p1]*=1+dep*u**2
for w,bn in ENT:                                       # the subject's upbeat and its leap of a sixth
    e=ent_on(bn); mul[e]*=1.035; mul[e+6]*=1.05; mul[e+7]*=1.015
for t0,d in ((at_(23,8),.05),(at_(23,9),.03),(at_(24),.05),(at_(43),.07),(at_(43,1),.03),(at_(33,4),.03),(at_(33,8),.03),(at_(33,12),.03),(at_(37,8),.03),(at_(47,8),.04),(at_(50),.05)): mul[t0]*=1+d
mul*=np.tile([1.014,.996,.992,.998],bars*4)            # sixteenths grouped by the beat, not typed
mul/=mul[:at_(49)].mean()                              # rubato gives back what it takes: mean pulse stays 90
sl=60/BPM/4*mul; cum=np.concatenate([[0],np.cumsum(sl)])
def sec(t):
    b=int(np.clip(np.floor(t),0,N16-1)); return cum[b]+(t-b)*sl[b]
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
        i0=max(j for j,(p,_) in enumerate(PH) if p<=n.on or j==0); p0=PH[i0][0]; p1=PH[i0+1][0] if i0+1<len(PH) else N16
        x_=(n.on-p0)/max(1,p1-p0); vel+=2.6*np.sin(np.pi*min(1,max(0,x_))**.85)-1.2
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
        if v=='S' and n.on==22*16+12:                      # cadential trill, upper auxiliary first
            K=[0,.64,1.2,1.7,2.16,2.58,3.0]
            for k in range(6): ev.append((n.on+K[k],n.on+K[k+1],n.m+1+(1 if k%2==0 else 0),int(round(vel-1-k*.6)),v))
            continue
        ev.append((n.on,off,n.m+1,int(round(np.clip(vel,30,100))),v))
o=(bars-1)*16; ev+= [(o,o+16,68,60,'A'),(o,o+16,49,64,'B')]
# touch: within a simultaneity the more prominent voice speaks a few ms early
grp={}
for e in ev: grp.setdefault(e[0],[]).append(e)
ev=[]
for a,es in grp.items():
    if a==(bars-1)*16:                                 # last chord gently unfolded from the bass
        for k,e in enumerate(sorted(es,key=lambda e:e[2])): ev.append((a+.016*k/sl[-1],*e[1:]))
        continue
    mv=np.mean([e[3] for e in es])
    for e in es:
        ms=float(np.clip((e[3]-mv)*.9,-7,13)) if len(es)>1 else 0
        ev.append((a-ms/1000/sl[int(a)],*e[1:]))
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
    for b in range(N16):
        u=int(round(sl[b]*4e6))
        if u!=l: e.append((b*TP//4,1,b'\xff\x51\x03'+struct.pack('>I',u)[1:]));l=u
    tr.append(pack(e))
    for c,(v,name) in enumerate((('S','Soprano'),('A','Alto'),('B','Bass'))):
        e=[(0,0,nm(name)),(0,0,bytes([0xC0|c,0]))]
        for a,b,m,vel,w in ev:
            if w==v: e+= [(tk(a),2,bytes([0x90|c,m,vel])),(tk(b),1,bytes([0x80|c,m,64]))]
        tr.append(pack(e))
    open(fn,'wb').write(b'MThd'+struct.pack('>IHHH',6,1,len(tr),TP)+b''.join(tr))
if __name__=='__main__':
    midi('fugue.mid'); vs=[e[3] for e in ev]; print('notes',len(ev),'vel',min(vs),max(vs),'dur',cum[-1])
