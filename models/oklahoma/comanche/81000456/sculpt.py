#!/usr/bin/env python3
"""Boulder Cabin (81000456), NW of Cache, Cache.
Evidence: Boulder Cabin single-story one-room c.16x24 ft cobblestone-in-mortar exterior, concrete slab, wood roof composition shingles, fireplace, several windows, two doors to 8-ft screened porch wrapping two sides with half-wall perimeter. Section 7 read; Photos viewed (steep gable, screened porch).
MATCH: score 38.3 at 1.7m, only candidate, 79.4m2 incl. porch; identity confident. Chosen GERS 9ca0ce1a-7dc9-40b2-9288-06f4b783877b v4, score 38.3, dist 1.7m, area 79.4m2, sources ['Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-98.675438175, 34.7017431), never NRHP point [-98.67544944599996, 34.70181436200005].
Frame: u width 9.61m at -45.5deg, v depth 8.32m, front facade at +v; walls are the exact Overture footprint prism.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="81000456"; NAME='Boulder Cabin'; GERS="9ca0ce1a-7dc9-40b2-9288-06f4b783877b"
ANG=-45.47; EAVE=3.0; TOTAL=5.4; W=9.61; D=8.32
WALL=[0.52, 0.46, 0.4, 1]; ROOF=[0.36, 0.32, 0.3, 1]; ACCENT=[0.8, 0.78, 0.72, 1]; TEXTURE="stone"
ANCHOR=(-98.675438175, 34.7017431)
FOOTPRINTS=[{'gersId': '9ca0ce1a-7dc9-40b2-9288-06f4b783877b', 'version': 4, 'outline': [[-98.675369, 34.7017385], [-98.6754421, 34.7018001], [-98.6755074, 34.7017477], [-98.6754342, 34.7016861], [-98.675369, 34.7017385]]}]
PRISM=[(4.8, 4.15), (-4.74, 4.16), (-4.8, -4.16), (4.75, -4.16)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ddeee53e39ab58c00bec3191d2594140dc7580713aab58c02eeaee95d45941402fcd63833bab58c088c55eded259414065e65d503aab58c066c7a1d9d0594140ddeee53e39ab58c00bec3191d2594140",-98.675438175,34.7017431)
T,_th=uv_transform(ANG)
# shift frame origin to footprint bounds centre so prism/faces align
_cu,_cv=-0.002,0.002
_T0=T
def T(u,v):
    x,y=_T0(u+_cu,v+_cv); return [x,y]
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (exact footprint prism, documented roof)
    s.prism(PRISM,0,EAVE,mat='wall')
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.35)
    # Stage 2: openings/features (documented bay rhythm)
    for i in range(3): s.win(F,(i+1)/(3+1),1.0,1.1,2.5,'rect')
    for i in range(2):
        s.win(Lf,(i+1)/(2+1),1.0,1.1,2.5,'rect'); s.win(Rt,(i+1)/(2+1),1.0,1.1,2.5,'rect')
    s.win(Bk,0.5,1.2,0.2,min(2.8,EAVE-0.4),'door')
    # Stage 3: materials/refinement (identity features from evidence)
    s.box(-W2,W2,D2,D2+2.4,2.55,2.8,mat='roof')
    s.box(-W2,W2,D2+2.25,D2+2.45,0,1.05,mat='wall')
    for i in range(6): s.column(-W2+0.4+i*(W-0.8)/5,D2+2.35,1.05,2.55,0.09,mat='trim')
    s.win(F,0.35,1.1,0.15,2.4,'door'); s.win(F,0.7,1.1,0.15,2.4,'door')
    s.chimney(-W*0.2,0,4.2,6.0,0.85)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.0m/total 5.4m from nomination form, story count and photo proportion; Overture height 3.4064807891845703 not used as sole source.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
