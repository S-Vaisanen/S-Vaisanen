from lib import *
V,bars,err=load(); assert not err
T=bars*16
at={v:[None]*T for v in V}
for v in V:
    for n in V[v]:
        for t in range(n.on,n.on+n.dur): at[v][t]=n
# --- alto hand/staff per beat (DP)
def cost(bt,h):
    c=0
    for t in range(bt*4,bt*4+4):
        a=at['A'][t]
        if not a: continue
        s,b=at['S'][t],at['B'][t]
        o=(s.m-a.m) if h=='R' and s else (a.m-b.m) if h=='L' and b else 0
        # attacks matter more than silently transferable holds
        w=1 if a.on==t or (s and s.on==t and h=='R') or (b and b.on==t and h=='L') else .4
        if o>16: c+=60*w
        elif o>14: c+=14*w
        elif o>12: c+=2*w
        p=a.m
        c+= (max(0,60-p)**1.5)*.35 if h=='R' else (max(0,p-61)**1.5)*.4
        if h=='L' and at['B'][t] is None and p<66: c-=.0
    return c
nb=bars*4;best={'R':(0,[]),'L':(3,[])}
for bt in range(nb):
    nw={}
    for h in 'RL':
        nw[h]=min(((best[g][0]+cost(bt,h)+(0 if g==h else 1e6 if (at['A'][bt*4] and at['A'][bt*4].on<bt*4) else 4.0),best[g][1]+[h]) for g in 'RL'),key=lambda x:x[0])
    best=nw
hand=min(best.values(),key=lambda x:x[0])[1]
for _b in ((42*4),(42*4+1)): hand[_b]='L'   # legibility: low alto of bar 43 on the lower staff
def split(on,d,rest=False):
    out=[]
    while d:
        p=on%16;q=p%4
        if q: k=min(d,4-q); 
        elif p==0: k=next(x for x in (16,12,8,6,4,3,2,1) if x<=d)
        elif p==8: k=next(x for x in (8,6,4,3,2,1) if x<=d)
        else: k=next(x for x in (6,4,3,2,1) if x<=d) if d<8 and p==4 else next(x for x in((4,3,2,1) if p==4 else (4,3,2,1)) if x<=d)
        if rest and k in(12,6,3): k={12:8,6:4,3:2}[k]
        if rest and d==16 and p==0:k=16
        if k==3 and q==0 and not rest: pass
        out.append((on,k));on+=k;d-=k
    return out
def stream(v):
    """events per bar: (on,dur,note|None,tie_start,tie_stop)"""
    ev=[];t=0
    for n in V[v]:
        if n.on>t: ev+= [(o,d,None,0,0) for bt in _bars(t,n.on) for o,d in split(*bt,rest=True)]
        ps=[x for p in n.pieces for x in split(*p)]
        # merge pieces that may be written as one value within a bar half
        for i,(o,d) in enumerate(ps): ev.append((o,d,n,i<len(ps)-1,i>0))
        t=n.on+n.dur
    if t<T: ev+= [(o,d,None,0,0) for bt in _bars(t,T) for o,d in split(*bt,rest=True)]
    return ev
def _bars(a,b):
    while a<b:
        e=min(b,(a//16+1)*16); yield (a,e-a); a=e
DN={1:'16',2:'8',3:'8.',4:'4',6:'4.',8:'2',12:'2.',16:'1'}
ALT={-1:'',0:'is',1:'isis'}
def ly(n):
    o=n.oct-3; return n.step+ALT[n.alt]+("'"*o if o>0 else ","*(-o))
TR=[n for n in V['S'] if n.on==22*16+12]; assert TR and TR[0].dur==3
if __name__=='__main__':
    S,A,B=stream('S'),stream('A'),stream('B')
    def voice(ev,v):
        out=[];staff=None
        bm={}
        if v=='A':
            for hb in range(bars*2):
                if hand[hb*2]!=hand[hb*2+1]:
                    for q in (0,1):
                        g=[e for e in ev if e[2] and (hb*2+q)*4<=e[0]<(hb*2+q)*4+4 and e[1]<4]
                        if len(g)>1: bm[g[0][0]]='[';bm[g[-1][0]]=']'
        for o,d,n,ts,te in ev:
            if o%16==0: out.append('\n  %% %d\n  '%(o//16+1))
            pre=''
            if v=='A' and o%4==0 or (v=='A' and staff is None):
                h=hand[o//4]
                if h!=staff:
                    pre='\\change Staff = "%s" \\voice%s '%(('up','Two') if h=='R' else ('down','Three')); staff=h
                    if v=='A' and h=='L': pre=pre.replace('Three','One')
            if v!='A' and o%16==0:
                bar=o//16; hs={hand[k] for k in range(bar*4,bar*4+4) if any(at['A'][k*4+j] for j in range(4))}
                alone=('R' not in hs) if v=='S' else ('L' not in hs)
                pre+='\\oneVoice ' if alone else ('\\voiceOne ' if v=='S' else '\\voiceTwo ')
            if v=='A' and o==0: pre+='\\oneVoice '
            if v=='A' and o==32: pre+='\\voiceTwo '
            if n is None and v=='B' and d==16: pre+='\\once \\override MultiMeasureRest.staff-position = #0 ' if 'voiceTwo' in pre else ''
            if n is None:
                sk=(v=='S' and o<32)
                r=('s' if sk else 'R' if d==16 else 'r')+DN[d]
                out.append(pre+r+' ')
            else:
                k=ly(n)
                if o==(bars-1)*16 and v=='A': k='<eis\' gis\'>'
                if o==(bars-1)*16 and v=='B': k='<cis, cis>'
                out.append(pre+k+DN[d]+bm.get(o,'')+('~' if ts else '')+('\\trill' if n is TR[0] else '')+' ')
        return ''.join(out)
    src=r'''\version "2.25.12"
#(set-global-staff-size 19.6)
\paper {
  #(set-paper-size "a4")
  top-margin = 12\mm bottom-margin = 14\mm left-margin = 15\mm right-margin = 13\mm
  indent = 8\mm
  ragged-last-bottom = ##f ragged-bottom = ##f ragged-last = ##f
  print-page-number = ##t print-first-page-number = ##f
  oddHeaderMarkup = \markup \fill-line { \null \if \should-print-page-number \fontsize #-1 \fromproperty #'page:page-number-string }
  evenHeaderMarkup = \markup \fill-line { \if \should-print-page-number \fontsize #-1 \fromproperty #'page:page-number-string \null }
  tagline = ##f
  system-system-spacing = #'((basic-distance . 15) (minimum-distance . 10) (padding . 2.5) (stretchability . 14))
  markup-system-spacing.padding = #3
  last-bottom-spacing = #'((basic-distance . 1) (minimum-distance . 0) (padding . 1) (stretchability . 0))
  top-system-spacing = #'((basic-distance . 7) (minimum-distance . 5) (padding . 1.5) (stretchability . 0))
}
\header {
  title = \markup \fontsize #1.2 \normal-weight "Fugue in C-sharp Major"
  subtitle = \markup \normal-weight \italic "À 3 voix"
  subsubtitle = \markup \normal-weight "On a subject by Johann Sebastian Bach, BWV 848"
  composer = \markup \right-column \fontsize #-1 { "Subject: J. S. Bach (1685–1750)" "New composition: Claude, 2026" }
  poet = \markup \fontsize #-1 "(♩ = 90)"
  copyright = ##f
}
breaks = { \repeat unfold 3 { \repeat unfold 3 { s1*3 \break } s1*3 \pageBreak } \repeat unfold 4 { s1*3 \break } s1*3 }
global = { \key cis \major \time 4/4 }
sop = { \voiceOne SOP \bar "|." }
alt = { ALT }
bas = { \voiceTwo BAS }
\score {
  \new PianoStaff \with { \override StaffGrouper.staff-staff-spacing = #'((basic-distance . 11.5) (minimum-distance . 9) (padding . 1.2) (stretchability . 9)) } <<
    \new Staff = "up" << \clef treble \global \new Voice = "breaks" \breaks \new Voice = "s" \sop \new Voice = "a" \alt >>
    \new Staff = "down" << \clef bass \global \new Voice = "b" \bas >>
  >>
  \layout {
    \context { \Score
      \override BarNumber.font-size = #-2
      \override SpacingSpanner.common-shortest-duration = #(ly:make-moment 1/16)
    }
    \context { \Staff \accidentalStyle modern-cautionary \override AccidentalCautionary.font-size = #-3 }
    \context { \Voice \override Beam.auto-knee-gap = #6 }
  }
}
'''
    import sys
    src=src.replace('SYSC',sys.argv[1] if len(sys.argv)>1 else '19').replace('SOP',voice(S,'S')).replace('ALT',voice(A,'A')).replace('BAS',voice(B,'B'))
    open('fugue.ly','w').write(src)
    print('systems ok')
