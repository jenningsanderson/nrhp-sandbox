#!/usr/bin/env python3
"""Garnett, Elmer and Lela, House (11000337), 801 E. Commerce St., Altus.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF in cache-ok3-5 (see README for text-only flags). c.1927 two-story Mission Revival house approx 38x38ft excl front porch, east porte cochere, rear enclosed porch; flat foam roofs, stepped parapets with thick concrete caps, tile-end groups, arched openings, contributing two-story two-car brick garage rear. Section 7 read; Photos PDF not digitized (PNG placeholder) - text-only.
MATCH: REJECTED cand0 south across street; chosen cand1 north side score 21.9 dist 18.1m area 258.7, point longitude aligns, footprint includes rear garage - identity_held/complex. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u east width 13.9m, v north depth 21.7m, front generally south (-v) unless noted in build.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="11000337"; NAME="Garnett, Elmer and Lela, House"; GERS="6482d253-07b1-471a-9160-7730da4cfb8c"
ANG=0; EAVE=6.8; TOTAL=7.6; W=13.9; D=21.7
WALL=[0.8, 0.72, 0.62, 1]; ROOF=[0.5, 0.42, 0.36, 1]; ACCENT=[0.42, 0.3, 0.24, 1]; TEXTURE="stucco"
ANCHOR=(-99.32472600,34.64135610)
FOOTPRINTS=[
 {'gersId': '6482d253-07b1-471a-9160-7730da4cfb8c', 'version': 4, 'outline': [[-99.3246766, 34.6413392], [-99.3247007, 34.6413388], [-99.3247035, 34.6414668], [-99.3248269, 34.6414649], [-99.3248226, 34.6412708], [-99.3246751, 34.641273], [-99.3246766, 34.6413392]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000b2b15c80c7d458c047d224671752414040df71e5c7d458c0f4d3c96317524140645930f1c7d458c022bc87951b5241401c17c4f6c9d458c0168497851b5241401c00bbe4c9d458c09cf05c2915524140d514127ac7d458c06667d13b15524140b2b15c80c7d458c047d2246717524140",-99.32472600,34.64135610)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((W2,-D2),(-W2,-D2)); Bk=((-W2,D2),(W2,D2)); Lf=((-W2,D2),(-W2,-D2)); Rt=((W2,-D2),(W2,D2))
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-5.8,5.8,-D2,-D2+11.6,0,EAVE); s.box(-6.0,6.0,-D2-0.2,-D2+11.8,EAVE,EAVE+0.45,mat='trim')
    s.walls(-4.5,4.5,D2-7,D2,0,6.0); s.box(-4.7,4.7,D2-7.2,D2+0.2,6.0,6.4,mat='trim')
    #STAGE2
    s.win(F,0.5,1.5,0.25,2.9,'arch')
    for t in (.18,.82): s.win(F,t,1.3,1.1,3.1,'arch'); s.win(F,t,1.2,4.2,6.2)
    s.win(F,0.5,1.4,4.2,6.2,'arch')
    for t in (.25,.55,.85): s.win(Lf,t,1.2,1.1,3.1); s.win(Lf,t,1.2,4.2,6.2); s.win(Rt,t,1.2,4.2,6.2)
    s.win((( -4.5,D2),(4.5,D2)),0.32,2.6,0.1,2.8,'door'); s.win(((-4.5,D2),(4.5,D2)),0.72,2.6,0.1,2.8,'door')
    #STAGE3
    s.box(-3.4,3.4,-D2-2.0,-D2,3.3,3.65,mat='roof')
    for u in (-3.1,3.1): s.column(u,-D2-1.8,0.25,3.3,0.24)
    for u in (-5.8,-2.9,0,2.9,5.8): s.box(u-0.7,u+0.7,-D2-0.35,-D2+0.1,EAVE+0.45,EAVE+1.05,mat='trim')
    s.box(5.8,8.6,-D2+1,-D2+7,3.2,3.55,mat='roof'); s.steps(F,0.5,w=2.4,top=0.3,n=2)

    #STAGE5 fix: stepped parapet tiers, tile-end groups, porte-cochere supports
    for u in (5.9,8.35):
        for v in (-D2+1.5,-D2+6.5): s.column(u,v,0.15,3.2,0.2)  # canopy no longer floats
    s.box(5.7,8.7,-D2+0.9,-D2+7.1,3.55,3.8,mat='trim')
    for i,u in enumerate((-5.8,-2.9,0,2.9,5.8)):  # taller stepped parapet tiers
        s.box(u-0.85,u+0.85,-D2-0.42,-D2+0.12,EAVE+1.05,EAVE+1.45+(0.35 if i==2 else 0),mat='trim')
    for i in range(11):  # tile-end groups under front parapet
        u=-5.2+i*1.04; s.cyl(u,-D2-0.28,0.17,EAVE-0.55,EAVE-0.05,mat='roof',seg=8)
    for t in (0.25,0.55,0.85): s.win(Rt,t,1.2,1.1,3.1,'arch')  # arched side openings
    s.win(F,0.5,2.0,3.35,4.05,'arch')  # arched transom over entry

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 7.6m from nomination form, story count and photo proportion; Overture height noted in README where present.",photo_credit="NRHP nomination Photos PDF / Section 7 (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
