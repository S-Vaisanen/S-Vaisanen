from perform import *
bt=60/np.array([sl[i:i+4].sum() for i in range(0,N16,4)])
print('mean pulse bars 1-48: %.1f  total to final bar line %.1f s (before 122.8)'%(60*48*4/cum[at_(49)],cum[-1]))
for i in range(0,bars,3): print(' '.join(f'{b+1:>2}:'+'/'.join('%3.0f'%x for x in bt[b*4:b*4+4]) for b in range(i,min(bars,i+3))))
r=bt[1:192]/bt[:191]; print('beat-to-beat change: median %.1f%% max %.1f%%'%(np.median(abs(r-1))*100,abs(r-1).max()*100),'beat tempo sd (1-48) %.1f'%bt[:192].std())
L=[(e[0]-round(e[0])) for e in ev]; print('vel',min(e[3] for e in ev),max(e[3] for e in ev),'neg len',sum(e[1]<=e[0] for e in ev))
