\version "2.25.12"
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
sop = { \voiceOne 
  % 1
  \voiceOne s1 
  % 2
  \voiceOne s1 
  % 3
  \voiceOne r4 r8 cis''8 eis''16 dis''16 cis''16 dis''16 bis''8 gis''8 
  % 4
  \oneVoice dis''8 cis''16 bis'16 cis''8 ais''8 bis'8 gis''8 ais'8 fisis''8 
  % 5
  \voiceOne gis'4 bis'4 cis''8 eis''8 fis''16 eis''16 dis''16 eis''16 
  % 6
  \voiceOne ais''8 fis''8 dis''16 eis''16 fis''16 dis''16 gis''4~ gis''16 fis''16 eis''16 gis''16 
  % 7
  \voiceOne fis''4 dis''8 fis''8 eis''4. dis''8 
  % 8
  \voiceOne cis''4 bis'4 b'8 ais'8 gis'4 
  % 9
  \voiceOne cis''16 dis''16 eis''16 cis''16 gis''16 fis''16 dis''16 eis''16 fis''4 cis''4 
  % 10
  \voiceOne bis'16 cis''16 dis''16 bis'16 fis''16 eis''16 cis''16 dis''16 eis''4 bis'4 
  % 11
  \voiceOne ais'16 bis'16 cis''16 ais'16 eis''16 dis''16 bis'16 cis''16 dis''4 ais'4 
  % 12
  \voiceOne gis'8 bis'8 dis''16 eis''16 fisis''16 dis''16 gis''4~ gis''16 fisis''16 eis''16 dis''16 
  % 13
  \voiceOne bis'8 gis'8 ais'16 bis'16 cis''16 eis''16 dis''16 bis'16 cis''16 eis''16 fisis''16 eis''16 dis''16 cis''16 
  % 14
  \oneVoice bis'16 cis''16 dis''16 bis'16 gis''8 dis''8 cis''16 dis''16 eis''16 dis''16 fis'8 bis'8 
  % 15
  \voiceOne cis''16 dis''16 eis''16 cis''16 gis''4~ gis''4. eis''8 
  % 16
  \voiceOne fis''8 ais''8~ ais''16 gis''16 fis''16 ais''16 gisis''4 eis''16 fis''16 eis''16 dis''16 
  % 17
  \voiceOne cis''8 eis''8 dis''16 eis''16 fisis''16 gisis''16 ais''4~ ais''16 gis''16 fis''16 eis''16 
  % 18
  \voiceOne cis''8 eis''8 bis'16 cis''16 dis''16 bis'16 eis''16 cis''16 dis''16 bis'16 gisis'16 ais'16 bis'16 dis''16 
  % 19
  \voiceOne cis''16 dis''16 eis''16 cis''16 ais''4~ ais''8 gis''8 fisis''16 gis''16 ais''16 fisis''16 
  % 20
  \voiceOne gis''8 bis''8 r8 bis'8 cis''16 bis'16 ais'16 bis'16 gis''8 eis''8 
  % 21
  \voiceOne bis'8 ais'16 gis'16 ais'8 fisis''8 gis'8 eis''8 fisis'8 disis''8 
  % 22
  \voiceOne eis'16 fisis'16 gis'16 eis'16 bis'16 gis'16 ais'16 bis'16 cis''8 eis''8~ eis''16 dis''16 cis''16 bis'16 
  % 23
  \voiceOne ais'16 bis'16 cis''16 ais'16 fisis''4~ fisis''8 eis''8 disis''8.\trill eis''16 
  % 24
  \voiceOne eis''8 bis''8 gisis''4 gis''4 eis''8 ais''8 
  % 25
  \voiceOne fisis''4 dis''8 gis''8 fis''4 dis''8 fis''8 
  % 26
  \voiceOne eis''4. cis''8 dis''16 cis''16 b'16 cis''16 ais''8 fis''8 
  % 27
  \voiceOne cis''8 b'16 ais'16 b'8 gis''8 ais'8 fis''8 gis'8 eis''8 
  % 28
  \voiceOne fis'16 gis'16 ais'16 fis'16 cis''4~ cis''4 ais'16 b'16 cis''16 ais'16 
  % 29
  \voiceOne b'16 ais'16 b'16 cis''16 dis''4~ dis''4 bis'16 cis''16 dis''16 bis'16 
  % 30
  \voiceOne cisis''16 dis''16 eis''16 cisis''16 gis''4 fis''8 b'8 cis''16 b'16 ais'16 b'16 
  % 31
  \voiceOne gis''8 eis''8 b'8 ais'16 gis'16 ais'8 fis''8 gis'8 eis''8 
  % 32
  \voiceOne fis'8 dis''8 gis'8 eis''8 ais'8 fis''8 bis'8 gis''8 
  % 33
  \voiceOne cis''8 ais''16 fis''16~ fis''8 dis''16 eis''16~ eis''8 cis''16 dis''16~ dis''8 bis'16 cis''16~ 
  % 34
  \voiceOne cis''8 ais'16 bis'16~ bis'16 cis''16 dis''16 bis'16 eis''16 cis''16 dis''16 eis''16 fisis''16 dis''16 eis''16 fisis''16 
  % 35
  \voiceOne gis''8 dis''8 eis''16 dis''16 cis''16 dis''16 bis''8 gis''8 fis''4 
  % 36
  \voiceOne eis''8 bis'8 cis''16 bis'16 ais'16 bis'16 gis''8 eis''8 dis''4~ 
  % 37
  \voiceOne dis''16 cis''16 bis'16 ais'16 bis'8 fis''8 eis''4 r4 
  % 38
  \voiceOne cis''4 bis'4 b'8 ais'8 gis'4~ 
  % 39
  \voiceOne gis'8 gis''8~ gis''8 cis''8 dis''16 cis''16 b'16 cis''16 ais''8 fis''8 
  % 40
  \voiceOne ais'8 ais''8~ ais''8 dis''8 eis''16 dis''16 cis''16 dis''16 bis''8 gis''8 
  % 41
  \voiceOne cis''4 bis'8 gis'8 ais'16 gis'16 fis'16 gis'16 eis''8 cis''8 
  % 42
  \voiceOne gis'8 fis'16 eis'16 fis'8 dis''8 eis'8 cis''8 dis'8 bis'8 
  % 43
  \voiceOne cis'8 r8 r4 dis''4~ dis''16 cis''16 bis'16 dis''16 
  % 44
  \voiceOne cis''16 dis''16 eis''16 cis''16 fisis''4 gis''4~ gis''16 fis''16 eis''16 gis''16 
  % 45
  \voiceOne fis''8 ais''8 gis''8 fis''8 eis''8 ais'8 bis'16 ais'16 gis'16 ais'16 
  % 46
  \voiceOne fis''8 dis''8 ais'8 gis'16 fis'16 gis'8 eis''8 fis'8 dis''8 
  % 47
  \voiceOne eis'8 cis''8 dis'16 eis'16 fis'16 dis'16 fis'8 dis''8 eis'8 cis''8 
  % 48
  \voiceOne dis'8 bis'8 cis''8 gis'8 ais'16 gis'16 fis'16 gis'16 eis''8 cis''8 
  % 49
  \voiceOne gis'8 fis'16 eis'16 fis'8 dis''8 eis'8 cis''8 dis'8 bis'8 
  % 50
  \voiceOne cis''8 eis''8 fis''16 eis''16 dis''16 eis''16 cis''4 dis''8 bis'8 
  % 51
  \voiceOne cis''1  \bar "|." }
alt = { 
  % 1
  \change Staff = "up" \voiceTwo \oneVoice r4 r8 gis'8 ais'16 gis'16 fis'16 gis'16 eis''8 cis''8 
  % 2
  gis'8 fis'16 eis'16 fis'8 dis''8 eis'8 cis''8 dis'8 bis'8 
  % 3
  \voiceTwo cis'8 eis'16 gis'16 fisis'16 dis'16 eis'16 fisis'16 \change Staff = "down" \voiceOne gis'4~ gis'16 fisis'16 eis'16 dis'16 
  % 4
  bis8 gis8 ais16 bis16 cis'16 ais16 dis'16 bis16 cis'16 eis'16 fisis'16 gis'16 ais'16 cis'16 
  % 5
  \change Staff = "up" \voiceTwo bis8 dis'8 eis'16 dis'16 cis'16 dis'16 gis'8 eis'8 ais'4 
  % 6
  fis'8 ais'8 bis'16 ais'16 gis'16 ais'16 dis''8 bis'8 cis''4~ 
  % 7
  cis''8 ais'8 bis'4 cis''4~ cis''16 bis'16 ais'16 gis'16 
  % 8
  eis'8 cis'8 dis'16 eis'16 fis'16 ais'16 gis'16 eis'16 fis'16 dis'16 bis16 cis'16 dis'16 fis'16 
  % 9
  eis'4 cis''4 ais'4~ ais'16 fis'16 gis'16 eis'16 
  % 10
  dis'4 bis'4 gis'4~ gis'16 eis'16 fis'16 dis'16 
  % 11
  cis'4 ais'4 fisis'4~ fisis'16 dis'16 eis'16 cis'16 
  % 12
  bis4 \change Staff = "down" \voiceOne r8 dis'8 eis'16[ dis'16 cis'16 dis'16] \change Staff = "up" \voiceTwo bis'8[ gis'8] 
  % 13
  dis'8 cis'16 bis16 cis'8 ais'8 bis8[ gis'8] \change Staff = "down" \voiceOne ais8[ fisis'8] 
  % 14
  gis4 \change Staff = "up" \voiceTwo r4 r2 
  % 15
  r4 r8 eis''8 dis''16 eis''16 fis''16 eis''16 gis'8 cisis''8 
  % 16
  dis''8 ais'8 dis''4~ dis''4 bis'4 
  % 17
  ais'4 bis'8 dis''8 cis''4. bis'8 
  % 18
  ais'4 gisis'4 gis'8 fis'8 eis'4 
  % 19
  eis'8[ eis'8] \change Staff = "down" \voiceOne fis'16[ eis'16 dis'16 eis'16] \change Staff = "up" \voiceTwo cis''8 ais'8~ ais'4 
  % 20
  bis'4 ais'4 gis'4. fisis'8 
  % 21
  eis'4 \change Staff = "down" \voiceOne disis'4 dis'8 cis'8 bis4 
  % 22
  bis4 \change Staff = "up" \voiceTwo eis'4 gis'8 eis'8~ eis'4 
  % 23
  fisis'4 ais'4~ ais'8 gis'8 fisis'8 ais'8 
  % 24
  gis'8 bis'8 dis''4 cisis''4. ais'8 
  % 25
  cis''4. ais'8 bis'4. gis'8 
  % 26
  b'4. gis'8 \change Staff = "down" \voiceOne fis'4~ fis'16 eis'16 dis'16 cis'16 
  % 27
  ais8 cis'8 gis16 ais16 b16 gis16 cis'16[ ais16 b16 dis'16] \change Staff = "up" \voiceTwo eis'16[ fis'16 gis'16 b16] 
  % 28
  ais4 \change Staff = "down" \voiceOne ais16[ b16 cis'16 ais16] \change Staff = "up" \voiceTwo fisis'16 eis'16 dis'16 eis'16 fisis'4 
  % 29
  gis'4 \change Staff = "down" \voiceOne b16[ cis'16 dis'16 b16] \change Staff = "up" \voiceTwo gisis'16 fisis'16 eis'16 fisis'16 gisis'4 
  % 30
  ais'4 cisis''4 dis''8 gis'8 fis'4 
  % 31
  ais'4 gis'8 cisis'8 dis'16 eis'16 fis'16 dis'16 b16 ais16 gis16 b16 
  % 32
  ais8 fis'8 cis'16 dis'16 eis'16 gis'16 fis'16 eis'16 fis'16 ais'16 dis'16 gis'16 fis'16 bis'16 
  % 33
  ais'8 cis''8 bis'16 cis''16 bis'8 ais'16 bis'16 ais'8 gis'16 ais'16 gis'8 
  % 34
  fis'16 gis'16 fis'8 gis'8 fis'8 gis'4 ais'8 cis''8 
  % 35
  bis'4 gis'8 eis'8 \change Staff = "down" \voiceOne fis'16[ eis'16 dis'16 eis'16] \change Staff = "up" \voiceTwo cis''8[ ais'8] 
  % 36
  gis'4. cis'8 \change Staff = "down" \voiceOne dis'16[ cis'16 bis16 cis'16] \change Staff = "up" \voiceTwo ais'8[ fis'8]~ 
  % 37
  fis'4 gis'16 ais'16 bis'16 gis'16 cis''4~ cis''16 bis'16 ais'16 gis'16 
  % 38
  eis'8 cis'8 dis'16 eis'16 fis'16 dis'16 gis'16 eis'16 fis'16 dis'16 bis16 cis'16 dis'16 fis'16 
  % 39
  eis'8 r8 r4 r4 cis''16 b'16 ais'16 gis'16 
  % 40
  fisis'8 ais'8 cis''4 bis'4 dis''16 cis''16 bis'16 ais'16 
  % 41
  gis'16 fis'16 eis'16 gis'16 fis'4 eis'8[ ais8] \change Staff = "down" \voiceOne bis16[ ais16 gis16 ais16] 
  % 42
  \change Staff = "up" \voiceTwo fis'8[ dis'8] \change Staff = "down" \voiceOne ais8[ gis16 fis16] \change Staff = "up" \voiceTwo gis8 eis'8 fis8 dis'8 
  % 43
  \change Staff = "down" \voiceOne eis8 cis'8 dis8 fis'8 \change Staff = "up" \voiceTwo bis'16 ais'16 gis'16 bis'16 eis'4 
  % 44
  eis'4 ais'16 fisis'16 gis'16 ais'16 dis''16 eis''16 fis''16 dis''16 cis''4 
  % 45
  ais'16 bis'16 ais'16 cis''16 bis'4 cis''8 cis'8 eis'4 
  % 46
  bis'8 ais'8 cis'8 bis8 cis'16 dis'16 eis'16 cis'16 ais16 cis'16 dis'8 
  % 47
  cis'8[ b8] \change Staff = "down" \voiceOne ais4 a4 gis4 
  % 48
  fis4 eis8 cis'8 \change Staff = "up" \voiceTwo eis'4 gis'8 ais'8 
  % 49
  cis'4 ais8 fis'8 \change Staff = "down" \voiceOne cis'16 bis16 ais16 gis16 fis4 
  % 50
  eis8 gis8 ais16 gis16 fis16 gis16 \change Staff = "up" \voiceTwo eis'8 cis'8 fis'4 
  % 51
  <eis' gis'>1  }
bas = { \voiceTwo 
  % 1
  \oneVoice R1 
  % 2
  \oneVoice R1 
  % 3
  \voiceTwo \once \override MultiMeasureRest.staff-position = #0 R1 
  % 4
  \voiceTwo \once \override MultiMeasureRest.staff-position = #0 R1 
  % 5
  \oneVoice R1 
  % 6
  \oneVoice R1 
  % 7
  \oneVoice r4 r8 gis8 ais16 gis16 fis16 gis16 eis'8 cis'8 
  % 8
  \oneVoice gis8 fis16 eis16 fis8 dis'8 eis8 cis'8 dis8 bis8 
  % 9
  \oneVoice cis4 r8 cis8 dis16 cis16 b,16 cis16 ais8 fis8 
  % 10
  \oneVoice bis,4 r8 bis,8 cis16 bis,16 ais,16 bis,16 gis8 eis8 
  % 11
  \oneVoice ais,4 r8 ais,8 bis,16 ais,16 gis,16 ais,16 fisis8 dis8 
  % 12
  \voiceTwo gis,4 ais,8 dis8 bis2 
  % 13
  \voiceTwo gis4 fisis4 fis8 eis8 dis4 
  % 14
  \voiceTwo gis,4 gis8 fis8 bis,4 gis,16 bis,16 dis16 gis,16 
  % 15
  \oneVoice cis8 gis8 eis8 cis8 cisis4 ais,16 cisis16 eis16 ais,16 
  % 16
  \oneVoice dis8 fis8 ais8 bis8 ais16 bis16 cis'16 bis16 dis8 gisis8 
  % 17
  \oneVoice ais8 r8 r8 eis8 fis16 eis16 dis16 eis16 cis'8 ais8 
  % 18
  \oneVoice eis8 dis16 cis16 dis8 bis8 cis8 ais8 bis,8 gisis8 
  % 19
  \voiceTwo ais,4 ais4 fisis4 bis,8 disis8 
  % 20
  \oneVoice eis8 gis8 disis8 bis8 eis'4~ eis'16 dis'16 cis'16 bis16 
  % 21
  \voiceTwo gis8 eis8 fisis16 gis16 ais16 fisis16 bis16 gis16 ais16 fisis16 disis16 eis16 fisis16 ais16 
  % 22
  \voiceTwo gis8 eis8 gis8 eis8 cis4 ais,4 
  % 23
  \oneVoice cis4 bis,16 cisis16 disis16 bis,16 eis8 ais,8 bis,4 
  % 24
  \oneVoice eis,4 eis16 fisis16 gisis16 eis16 ais16 gis16 fisis16 eis16 ais,16 bis,16 cisis16 ais,16 
  % 25
  \oneVoice dis16 cis16 bis,16 ais,16 dis16 eis16 fisis16 dis16 gis16 fis16 eis16 dis16 gis,16 ais,16 bis,16 gis,16 
  % 26
  \voiceTwo cis16 dis16 eis16 cis16 gis16 eis16 fis16 gis16 ais2 
  % 27
  \voiceTwo fis4 eis4 e8 dis8 cis4 
  % 28
  \voiceTwo fis,4 r4 r2 
  % 29
  \voiceTwo \once \override MultiMeasureRest.staff-position = #0 R1 
  % 30
  \oneVoice r4 r8 ais,8 b,16 ais,16 gis,16 ais,16 fis8 dis8 
  % 31
  \oneVoice ais,8 gis,16 fis,16 gis,8 eis8 fis,8 dis8 eis,8 cisis8 
  % 32
  \oneVoice dis,4 cis4 ais,4 gis,4 
  % 33
  \oneVoice ais,8 fis8 gis,8 eis8 fis,8 dis8 eis,8 cis8 
  % 34
  \oneVoice dis,8 bis,8 gis,4 cis8 eis8 dis8 dis,8 
  % 35
  \voiceTwo gis,4 gis4~ gis2 
  % 36
  \voiceTwo gis2. gis,4 
  % 37
  \oneVoice gis,4 bis,8 gis,8 ais,16 gis,16 fis,16 gis,16 eis8 cis8 
  % 38
  \oneVoice gis,8 fis,16 eis,16 fis,8 dis8 eis,8 cis8 dis,8 bis,8 
  % 39
  \oneVoice cis,4 cis16 dis16 eis16 cis16 fis4 fis,4 
  % 40
  \oneVoice dis,4 dis16 eis16 fisis16 dis16 gis4 gis,4 
  % 41
  \voiceTwo eis4 dis8 gis,8 cis4 eis8 fis8 
  % 42
  \voiceTwo bis,4 dis8 bis,8 cis16 dis16 cis16 ais,16 fis,16 ais,16 gisis,8 
  % 43
  \voiceTwo ais,16 bis,16 cis16 ais,16 fis,16 gis,16 ais,16 fis,16 gis,4 gisis,4 
  % 44
  \oneVoice ais,4 cis4 bis,4 cis8 eis8 
  % 45
  \oneVoice dis8 fis8 gis8 gis,8 ais,16 gis,16 fis,16 gis,16 eis8 cis8 
  % 46
  \oneVoice gis,8 fis,16 eis,16 fis,8 dis8 eis,8 cis8 dis,8 bis,8 
  % 47
  \voiceTwo cis,4 cis4~ cis2 
  % 48
  \voiceTwo cis4 cis4 cis4 cis8 ais,8 
  % 49
  \voiceTwo eis8 cis8 fis,16 gis,16 ais,16 fis,16 gis,4 gis,4 
  % 50
  \voiceTwo cis1 
  % 51
  \oneVoice <cis, cis>1  }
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
