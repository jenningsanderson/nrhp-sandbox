#!/usr/bin/env python3
"""Endicott Hotel (87000818), 1--3 S. Main St., Concord.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos). 1892-94 four-story red brick hotel/block, flat roof+parapet, long E-W, west Main St facade with NW circular oriel tower (2nd-4th story + blank 5th + bellcap), paired central bays, arched double window+balcony, 3-sided projecting bay; north 14 bays with 3 projecting bays, pilasters, marble stringcourses/keystones; south 11 bays, east 4; ground storefronts. Photos viewed west/south.
MATCH: Chosen 05ee58b6 score115 dist0 point-in-footprint name-sim 1.00 'Endicott Hotel' area690.3m2 42.2x17.1m; confident. Rejected 229559fe Hotel Concord south.
Anchor = footprint ring vertex-mean, never NRHP point. Frame: u width 42.2m at 13.1deg, v depth 17.1m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="87000818"; NAME="Endicott Hotel"; GERS="05ee58b6-b303-4cff-bb68-955ba616c3cc"
ANG=13.1; EAVE=15.0; TOTAL=18.6; W=42.2; D=17.1
WALL=[0.46, 0.24, 0.17, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.85, 0.82, 0.75, 1]; TEXTURE="brick"
ANCHOR=(-71.5352291,43.2041295)
FOOTPRINTS=[
 {'gersId': '05ee58b6-b303-4cff-bb68-955ba616c3cc', 'version': 2, 'outline': [[-71.5349994, 43.2042411], [-71.5355072, 43.2041634], [-71.5354568, 43.2040136], [-71.5349529, 43.2040998], [-71.5349994, 43.2042411]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000004c981f6e3de251c0e17f8692249a454071b1fdbf45e251c02405bb06229a4540ef1a99ec44e251c039f81d1e1d9a45409f9916ab3ce251c0610f37f11f9a45404c981f6e3de251c0e17f8692249a4540",-71.5352291,43.2041295)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,D2),(-W2,-D2)); Rt=((W2,-D2),(W2,D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # stage 1
    s.walls(-W2,W2,-D2,D2,0,EAVE); s.box(-W2-0.25,W2+0.25,-D2-0.25,D2+0.25,EAVE,EAVE+0.55,mat='wall')
    s.cyl(-W2+0.4,D2-0.4,2.25,3.8,16.4,mat='trim',seg=14); s.cone(-W2+0.4,D2-0.4,2.55,16.4,TOTAL,mat='trim',seg=14)  # white circular oriel + bellcap (stage-5)
    for u in (-6.0,7.0,15.5): s.box(u-2.3,u+2.3,D2,D2+1.15,3.8,11.4,mat='trim')  # white north projecting bays (stage-5)
    s.box(-W2-1.15,-W2,-5.8,-1.2,3.8,11.4,mat='trim')  # white west projecting bay (stage-5)
    # stage 2
    N=((-W2,D2),(W2,D2)); S=((W2,-D2),(-W2,-D2)); Wf=((-W2,-D2),(-W2,D2)); Ef=((W2,D2),(W2,-D2))
    for i in range(14):
     t=(i+0.5)/14
     for h0,h1 in ((4.6,7.2),(8.2,10.8),(12.2,14.4)): s.win(N,t,1.05,h0,h1)
    for i in range(11):
     t=(i+0.5)/11
     for h0,h1 in ((4.6,7.2),(8.2,10.8),(12.2,14.4)): s.win(S,t,1.05,h0,h1)
    for i in range(7):
     t=(i+0.5)/7
     for h0,h1 in ((4.6,7.2),(8.2,10.8),(12.2,14.4)): s.win(Wf,t,1.05,h0,h1)
    for i in range(4):
     t=(i+0.5)/4
     for h0,h1 in ((4.6,7.2),(8.2,10.8),(12.2,14.4)): s.win(Ef,t,1.05,h0,h1)
    for t in (0.16,0.36,0.62,0.84): s.win(N,t,2.4,0.5,3.5); s.win(S,t,2.2,0.5,3.5)
    s.win(Wf,0.5,1.7,0.3,3.5,'door'); s.win(Wf,0.18,2.4,0.5,3.5); s.win(Wf,0.84,2.4,0.5,3.5)
    s.win(Wf,0.5,1.9,8.2,11.0,'arch')
    for h0 in (5.0,8.6,12.4): s.win(((-W2-1.9,D2-0.4),(-W2+0.4,D2+1.9)),0.5,1.25,h0,h0+2.2,'arch')
    # stage 3
    s.band(-W2,W2,-D2,D2,11.35,11.7,mat='trim',off=0.12); s.band(-W2,W2,-D2,D2,14.65,15.0,mat='trim',off=0.14); s.band(-W2,W2,-D2,D2,3.7,4.05,mat='trim',off=0.1)
    for u in (-15,-9,-3,3,9,15): s.box(u-0.45,u+0.45,D2-0.1,D2+0.32,3.8,14.65,mat='wall')  # pilasters stop below parapet (stage-5)
    for u in (-6.0,7.0,15.5): s.rail(((u-2.3,D2+1.18),(u+2.3,D2+1.18)),11.4,12.35,n=11)
    s.rail(((-W2-1.18,-5.8),(-W2-1.18,-1.2)),11.4,12.35,n=11)
    # stage-5: invented roof chimneys removed; balcony under west arched window + keystones + bay-front windows
    s.box(-W2-0.8,-W2,-1.15,1.15,7.85,8.12,mat='trim'); s.rail(((-W2-0.78,-1.15),(-W2-0.78,1.15)),8.12,9.0,n=7)
    s.box(-W2-0.18,-W2, -0.16,0.16,11.0,11.45,mat='trim')  # keystone over arched balcony window
    for i in range(14):
     u=-W2+(i+0.5)/14*W; s.box(u-0.14,u+0.14,D2,D2+0.18,14.4,14.72,mat='trim')
    for u in (-6.0,7.0,15.5):
     for h0,h1 in ((4.6,7.2),(8.2,10.8)): s.win(((u-1.6,D2+1.15),(u+1.6,D2+1.15)),0.5,1.1,h0,h1)
    for h0,h1 in ((4.6,7.2),(8.2,10.8)): s.win(((-W2-1.15,-5.4),(-W2-1.15,-1.6)),0.5,1.1,h0,h1)
    s.steps(Wf,0.5,w=2.6,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 15.0m/total 18.6m from nomination form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
