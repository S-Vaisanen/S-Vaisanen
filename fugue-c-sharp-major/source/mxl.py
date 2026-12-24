from export import *
from xml.sax.saxutils import escape
TY={1:('16th',0),2:('eighth',0),3:('eighth',1),4:('quarter',0),6:('quarter',1),8:('half',0),12:('half',1),16:('whole',0)}
ACC={0:'natural',1:'sharp',2:'double-sharp'}
extra={('A',(bars-1)*16):[N('g',0,4,(bars-1)*16,16,'A')],('B',(bars-1)*16):[N('c',0,3,(bars-1)*16,16,'B')]}
evs={v:stream(v) for v in 'SAB'}
# accidentals per staff per bar
state={}
def acc(n,st,bar,o,v,te):
    k=(st,bar,n.d); alt=n.alt+1
    cur=state.get(k,1); state[k]=alt
    return ACC[alt] if (alt!=cur and not te) else None
# compute accidentals in time order
AC={}
allev=sorted([(e[0],'SAB'.index(v),v,i) for v in 'SAB' for i,e in enumerate(evs[v]) if e[2]])
for o,_,v,i in allev:
    n=evs[v][i][2]; st=1 if v=='S' else 2 if v=='B' else (1 if hand[o//4]=='R' else 2)
    AC[(v,i)]=acc(n,st,o//16,o,v,evs[v][i][4])
out=['''<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE score-partwise PUBLIC "-//Recordare//DTD MusicXML 4.0 Partwise//EN" "http://www.musicxml.org/dtds/partwise.dtd">
<score-partwise version="4.0">
<work><work-title>Fugue in C-sharp Major</work-title></work>
<movement-title>À 3 voix — on a subject by Johann Sebastian Bach, BWV 848</movement-title>
<identification><creator type="composer">Claude (new composition, 2026)</creator><creator type="subject">Johann Sebastian Bach (fugue subject, BWV 848)</creator></identification>
<part-list><score-part id="P1"><part-name>Piano</part-name><score-instrument id="P1-I1"><instrument-name>Piano</instrument-name></score-instrument><midi-instrument id="P1-I1"><midi-channel>1</midi-channel><midi-program>1</midi-program></midi-instrument></score-part></part-list>
<part id="P1">''']
def note(n,o,d,v,i,ts,te,bar,chord=False):
    st=1 if v=='S' else 2 if v=='B' else (1 if hand[o//4]=='R' else 2)
    ty,dot=TY[d]; vn={'S':1,'A':2,'B':3}[v]
    x='<note>'+('<chord/>' if chord else '')
    if n is None: x+='<rest%s/>'%(' measure="yes"' if d==16 else '')
    else: x+=f'<pitch><step>{n.step.upper()}</step>'+(f'<alter>{n.alt+1}</alter>' if n.alt+1 else '')+f'<octave>{n.oct}</octave></pitch>'
    x+=f'<duration>{d}</duration>'
    if n: x+=('<tie type="stop"/>' if te else '')+('<tie type="start"/>' if ts else '')
    x+=f'<voice>{vn}</voice><type>{ty}</type>'+'<dot/>'*dot
    a=AC.get((v,i)) if n and not chord else None
    if a: x+=f'<accidental>{a}</accidental>'
    if n and d<16 and not(v=='A' and o<32): x+='<stem>%s</stem>'%('up' if v=='S' or (v=='A' and st==2) else 'down')
    x+=f'<staff>{st}</staff>'
    if n and not chord: x+=beams.get((v,i),'')
    no=''
    if n: no+=('<tied type="stop"/>' if te else '')+('<tied type="start"/>' if ts else '')+('<ornaments><trill-mark/></ornaments>' if n is TR[0] else '')
    return x+(f'<notations>{no}</notations>' if no else '')+'</note>'
beams={}
for v in 'SAB':
    g={}
    for i,e in enumerate(evs[v]):
        if e[2] and e[1]<4: g.setdefault(e[0]//4,[]).append(i)
    for bt,ix in g.items():
        # contiguous only
        if len(ix)<2 or any(evs[v][a][0]+evs[v][a][1]!=evs[v][b][0] for a,b in zip(ix,ix[1:])): continue
        for k,i in enumerate(ix):
            s='<beam number="1">%s</beam>'%('begin' if k==0 else 'end' if k==len(ix)-1 else 'continue')
            six=lambda j:0<=j<len(ix) and evs[v][ix[j]][1] in(1,)
            if six(k):
                L,R=six(k-1),six(k+1)
                s+='<beam number="2">%s</beam>'%('continue' if L and R else 'end' if L else 'begin' if R else 'backward hook' if k else 'forward hook')
            beams[(v,i)]=s
for bar in range(bars):
    out.append(f'<measure number="{bar+1}">')
    if bar==0: out.append('<attributes><divisions>4</divisions><key><fifths>7</fifths><mode>major</mode></key><time symbol="common"><beats>4</beats><beat-type>4</beat-type></time><staves>2</staves><clef number="1"><sign>G</sign><line>2</line></clef><clef number="2"><sign>F</sign><line>4</line></clef></attributes><direction placement="above"><direction-type><metronome parentheses="yes"><beat-unit>quarter</beat-unit><per-minute>100</per-minute></metronome></direction-type><staff>1</staff><sound tempo="100"/></direction>')
    for v in 'SAB':
        if v!='S': out.append('<backup><duration>16</duration></backup>')
        if v=='S' and bar<2: out.append('<forward><duration>16</duration><voice>1</voice><staff>1</staff></forward>');continue
        for i,(o,d,n,ts,te) in enumerate(evs[v]):
            if o//16!=bar: continue
            out.append(note(n,o,d,v,i,ts,te,bar))
            for x in extra.get((v,o),[]): out.append(note(x,o,d,v,i,0,0,bar,True))
    if bar==bars-1: out.append('<barline location="right"><bar-style>light-heavy</bar-style></barline>')
    out.append('</measure>')
out.append('</part></score-partwise>')
open('fugue.musicxml','w').write('\n'.join(out))
