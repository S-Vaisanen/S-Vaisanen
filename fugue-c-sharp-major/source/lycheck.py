import re
from lib import *
V,_,_=load(); s=open('fugue.ly').read(); ok=True
for v,k in(('S','sop'),('A','alt'),('B','bas')):
    b=re.search(r'\n'+k+r' = \{(.*?)\}\n',s,re.S)[1]
    b=re.sub(r'%[^\n]*','',b); b=re.sub(r'\\change Staff = "\w+"','',b); b=re.sub(r'\\once \\override \S+ = #\S+','',b); b=re.sub(r'\\\w+','',b).replace('"|."','')
    b=re.sub(r"<(\S+) [^>]*>",r'\1',b); out=[];tied=False;t=0
    for w in b.split():
        m=re.fullmatch(r"(?:([a-g])(isis|is)?('*|,*)|[rRs])(\d+)(\.?)[\[\]]?(~)?",w); assert m,w
        d=16//int(m[4]); d+=d//2 if m[5] else 0
        if m[1]:
            p=PC[m[1]]+{'isis':2,'is':1,None:0}[m[2]]+48+12*(m[3].count("'")-m[3].count(","))
            if tied: out[-1][2]+=d
            else: out.append([t,p,d])
        tied=bool(m[6]); t+=d
    e=[[n.on,n.m+1,n.dur] for n in V[v]]; ok&=out==e; print(k,len(out),len(e),'pitch, onset, length identical:',out==e)
