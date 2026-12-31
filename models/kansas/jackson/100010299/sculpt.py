#!/usr/bin/env python3
"""Hotel Josephine (100010299), 501 Ohio Avenue, Holton.
Evidence: 1889 two-story Commercial Italianate hotel, NW corner 5th/Ohio, bright red painted brick, white painted stone foundation/accents, flat roof with parapet and decorative cornice, tall 2nd-story windows with limestone accents, tall arched 1st-floor south windows, corner entry (SE, altered, dome removed), 1-story concrete south porch with wrought-iron railing and fabric awning/sign, east facade three sections with many windows and two 1st-floor bay windows, north rear 6 windows + garage door, west deck/arched basement doors. KHRI nomination Section 7 + historic figures viewed; no modern photo sheet in KHRI PDF.
MATCH: REJECTED nearest 25ff45ed (score 34.1, 5.9m, 20.8m2 3.3x6.4m fragment, far too small for 2-story hotel). Chosen f6cf7049 OSM 442.9m2 14.8x29.8m, score 21.6, dist 18.4m (<=25m, Ohio Ave east side), size/orientation convergence with south front + long east facade. identity_held: assumptive match, NRHP point offset east into Ohio Ave. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east 14.8m at 0.4deg, v north 29.8m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="100010299"; NAME="Hotel Josephine"; GERS="f6cf7049-c215-48ff-84f6-c6b058309d3c"
ANG=0.4; EAVE=7.6; TOTAL=8.2; W=14.8; D=29.8
WALL=[0.62, 0.22, 0.16, 1]; ROOF=[0.3, 0.28, 0.27, 1]; ACCENT=[0.88, 0.85, 0.8, 1]; TEXTURE="brick"
ANCHOR=(-95.7337862,39.4651261)
FOOTPRINTS=[
 {'gersId': 'f6cf7049-c215-48ff-84f6-c6b058309d3c', 'version': 1, 'outline': [[-95.7338709, 39.4652612], [-95.7338735, 39.464992], [-95.7337015, 39.464991], [-95.7336989, 39.4652602], [-95.7338709, 39.4652612]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000001cbfa6bdf7ee57c0820cd3ad8dbb4340ab798ec8f7ee57c069739cdb84bb4340ace122f7f4ee57c098f738d384bb43401d273becf4ee57c0b2906fa58dbb43401cbfa6bdf7ee57c0820cd3ad8dbb4340",-95.7337862,39.4651261)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2+0.4,W2-0.4,-D2+0.4,D2-0.4,EAVE,TOTAL-0.25,mat='roof')  # flat roof inside parapet
    s.band(-W2,W2,-D2,D2,EAVE,TOTAL,mat='wall',off=0.05)  # parapet
    S=((W2,-D2),(-W2,-D2)); E=((W2,-D2),(W2,D2)); N=((-W2,D2),(W2,D2)); Ws=((-W2,D2),(-W2,-D2))
    for t in (0.16,0.30,0.44,0.58,0.72,0.86): s.win(S,t,1.0,4.2,7.0)  # tall 2nd-story south windows
    for t in (0.30,0.44,0.58,0.72,0.86): s.win(S,t,1.1,0.9,3.6,'arch')  # tall arched 1st-floor south
    s.win(((W2-1.7,-D2),(W2,-D2+1.7)),0.5,1.5,0.1,3.2,'door')  # altered SE corner entry, diagonal
    for ts in ((0.08,0.16,0.24),(0.42,0.52,0.62),(0.76,0.84,0.92)):  # east facade, three sections
        for t in ts: s.win(E,t,1.0,4.2,7.0); s.win(E,t,1.0,0.9,3.6)
    for v in (-D2+9.9,-D2+19.9): s.box(W2,W2+0.14,v-0.22,v+0.22,0.7,7.25,mat='trim')  # section piers
    for t in (0.2,0.5,0.8): s.win(N,t,1.0,4.2,7.0)
    for t in (0.18,0.82): s.win(N,t,1.0,0.9,3.6)  # six north windows total with upper row
    s.win(N,0.5,1.0,0.9,3.6); s.win(N,0.5,2.6,0.0,2.8,'door')  # rear garage door below centre window
    for t in (0.25,0.5,0.75): s.win(Ws,t,0.95,4.2,7.0)  # west upper, reduced (unseen)
    for t in (0.35,0.65): s.win(Ws,t,1.1,0.1,2.4,'arch')  # arched basement doors
    s.band(-W2,W2,-D2,D2,7.25,7.6,mat='trim',off=0.12)  # decorative cornice
    s.band(-W2,W2,-D2,D2,3.85,4.05,mat='trim',off=0.07)  # white stone stringcourse
    s.band(-W2,W2,-D2,D2,0.0,0.7,mat='trim',off=0.06)  # white painted stone foundation
    s.box(-5.5,4.5,-D2-1.8,-D2,0.0,0.35,mat='trim')  # concrete south porch
    s.rail(((-5.5,-D2-1.75),(4.5,-D2-1.75)),0.35,1.25,n=14)  # wrought-iron railing
    s.box(-5.5,4.5,-D2-1.7,-D2,3.55,3.75,mat='accent')  # fabric awning/sign over porch (lettering not modelled)
    s.box(W2-1.9,W2+0.55,-D2-0.55,-D2+1.9,3.3,3.5,mat='accent')  # corner-entry awning over diagonal door
    for v in (-6.0,5.0):  # two east bay windows, glazed with trim base/cap
        s.box(W2,W2+0.55,v-0.8,v+0.8,0.8,3.7,mat='accent')
        s.box(W2-0.05,W2+0.62,v-0.88,v+0.88,3.7,3.88,mat='trim'); s.box(W2-0.05,W2+0.62,v-0.88,v+0.88,0.62,0.8,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.2m; see README heights note.",photo_credit="NRHP nomination/KHRI photos")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
