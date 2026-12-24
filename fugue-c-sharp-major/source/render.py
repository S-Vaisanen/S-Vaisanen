import numpy as np, soundfile as sf, scipy.signal as sg
from perform import *
SR=48000; D='../piano/smp/'
KEY={36:'C2',39:'Ds2',42:'Fs2',45:'A2',48:'C3',51:'Ds3',54:'Fs3',57:'A3',60:'C4',63:'Ds4',66:'Fs4',69:'A4',72:'C5',75:'Ds5',78:'Fs5',81:'A5',84:'C6'}
LAY=[(4,43),(5,46),(6,50),(7,56),(8,64),(9,72),(10,80),(11,88),(12,127)]
cache={}
def samp(k,l):
    if (k,l) not in cache:
        x,_=sf.read(f'{D}{KEY[k]}v{l}.flac',dtype='float32'); x=x[:SR*14]
        e=np.abs(x).max(1); i=int(np.argmax(e>.03*e.max())); i=max(0,i-48)
        x=x[i:].copy(); x[:24]*=np.linspace(0,1,24)[:,None]
        cache[(k,l)]=(x,20*np.log10(np.sqrt((x[:SR//2]**2).mean())))
    return cache[(k,l)]
lev={l:np.median([samp(k,l)[1] for k in (45,54,60,66,72,78)]) for l,_ in LAY}
print('layer levels',{k:round(float(v),1) for k,v in lev.items()})
rc={}
def tone(m,l):
    k=min(KEY,key=lambda q:abs(q-m)); s=m-k
    if (m,l) not in rc:
        x=samp(k,l)[0]
        rc[(m,l)]=x if s==0 else sg.resample_poly(x,*((185,196) if s==1 else (196,185)),axis=0).astype('float32')
        assert abs(s)<=1
    return rc[(m,l)]
END=sec(bars*16)+7.2; out=np.zeros((int(END*SR),2),'float32'); T0=.35
for a,b,m,vel,v in ev:
    l=next(l for l,hi in LAY if vel<=hi); last=a>=(bars-1)*16-.4
    g=10**((32*np.log10(vel/70)-lev[l]-26)/20)
    x=tone(m,l); on=sec(a); off=sec(b) if not last else sec(bars*16)+5.2
    n=int((off-on)*SR); tau=(.075 if m<55 else .055 if m<70 else .045)*(3 if last else 1)
    N=min(len(x),n+int(tau*7*SR)); y=x[:N]*g
    if N>n: y=y.copy(); y[n:]*=np.exp(-np.arange(N-n)/SR/tau)[:,None].astype('float32')
    f=min(480,N); y[-f:]*=np.linspace(1,0,f)[:,None]
    p=int((on+T0)*SR); y=y[:len(out)-p]; out[p:p+len(y)]+=y
# restrained room: early reflections + 1.2 s diffuse tail, low-passed
r=np.random.default_rng(3); n=int(1.5*SR); t=np.arange(n)/SR
ir=r.standard_normal((n,2))*np.exp(-6.9*t/1.2)[:,None]*np.minimum(1,t/.02)[:,None]
b_,a_=sg.butter(2,[140,4200],'band',fs=SR); ir=sg.lfilter(b_,a_,ir,axis=0); ir/=np.sqrt((ir**2).sum(0))
for d,gn in((.011,.35),(.017,.28),(.023,.24),(.031,.18)): 
    ir[int(d*SR),0]+=gn; ir[int(d*1.13*SR),1]+=gn
wet=np.stack([sg.fftconvolve(out[:,c],ir[:,c])[:len(out)] for c in(0,1)],1)
mix=out+wet*.14
mix=sg.sosfiltfilt(sg.butter(2,28,'high',fs=SR,output='sos'),mix,axis=0)
pk=np.abs(mix).max(); mix*=10**(-1.5/20)/pk
z=int(.25*SR); mix[-z:]*=np.linspace(1,0,z)[:,None]
sf.write('fugue.wav',mix,SR,subtype='PCM_24')
rms=20*np.log10(np.sqrt((mix**2).mean())); print('dur %.1f rms %.1f dB peak %.2f dBFS tail %.1f dB'%(len(mix)/SR,rms,20*np.log10(np.abs(mix).max()),20*np.log10(np.sqrt((mix[-SR//2:-z]**2).mean())+1e-9)))
