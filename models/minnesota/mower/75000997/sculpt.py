#!/usr/bin/env python3
"""Exchange State Bank (75000997), NW corner of Main and 1st Sts., Grand Meadow.
Evidence: NPS nomination Section 7 + Photos PDF viewed. 1910 Purcell & Elmslie Exchange State Bank: simple cubic mass, unconventional lack of visible corner supports, banking floor large windows (partially opaque south), unbroken row of second-story windows above, red-brown unglazed terracotta floral ornaments and polychrome mosaic framing sign over main east entrance (ornate cartouche photographed), north addition after north wall removed. Photo 1 is cartouche detail.
MATCH: identity_held assumptive: nearest candidate score28.5 dist11.5m area247m2 on NW corner Main/1st; named Grand Meadow Public Library candidate (27.5, south) explicitly rejected as library; east candidates rejected across Main St. Footprint likely includes north addition, modelled as cubic bank block within it.
Frame: u width 21.09m at 270.7deg, v depth 12.96m, front facade at +v, centre offset (1.37,1.54).
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="75000997"; NAME='Exchange State Bank'; GERS="bcf9b73d-63b8-462e-af63-6be6607a059b"
ANG=270.7; EAVE=7.4; TOTAL=8.2; W=21.09; D=12.96; CU=1.37; CV=1.54
WALL=[0.62, 0.42, 0.32, 1]; ROOF=[0.25, 0.24, 0.23, 1]; ACCENT=[0.45, 0.25, 0.18, 1]; TEXTURE="brick"
ANCHOR=(-92.57146803333335,43.70617636666666)
FOOTPRINTS=[{'gersId': 'bcf9b73d-63b8-462e-af63-6be6607a059b', 'version': 4, 'outline': [[-92.5715045, 43.7060683], [-92.5713666, 43.7060695], [-92.5713698, 43.7062602], [-92.5715308, 43.7062588], [-92.5715298, 43.7062006], [-92.5715067, 43.7062008], [-92.5715045, 43.7060683]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000014419c87932457c0049f307260da4540b6413745912457c0fe99417c60da4540033ba352912457c0b4bbf6bb66da454008aaebf5932457c0904138b066da45401fecb9f1932457c032b500c864da4540797cd690932457c05b34aec964da454014419c87932457c0049f307260da4540",-92.57146803333335,43.70617636666666)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
# shift frame origin to building centre within footprint
_T0=T
def T(u,v): return _T0(u+CU,v+CV)
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE); s.box(-W2-0.15,W2+0.15,-D2-0.15,D2+0.15,EAVE,EAVE+0.45,mat='wall')
    # Stage 2: openings/features
    for t in (0.16,0.34,0.66,0.84): s.win(F,t,1.5,0.9,3.6)
    s.win(F,0.5,1.7,0.2,3.4,'door')
    for t in (0.1,0.26,0.42,0.58,0.74,0.9): s.win(F,t,1.05,4.7,6.7); s.win(Rt,t,1.05,4.7,6.7)
    for t in (0.2,0.45,0.7,0.9): s.win(Rt,t,1.5,0.9,3.6); s.win(Lf,t,1.1,4.7,6.7)
    # Stage 3: materials/refinement
    s.box(-1.5,1.5,D2,D2+0.22,3.8,6.9,mat='accent'); s.win((( -1.5,D2+0.23),(1.5,D2+0.23)),0.5,1.5,4.4,6.4,'disc')
    s.band(-W2,W2,-D2,D2,4.25,4.55,mat='trim',off=0.08); s.band(-W2,W2,-D2,D2,7.05,7.4,mat='accent',off=0.08)
    s.steps(F,0.5,w=2.4,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 8.2m from nomination dimensions/storeys + photo proportion; Overture height not used as authority.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
