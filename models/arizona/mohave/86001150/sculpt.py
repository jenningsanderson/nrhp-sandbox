#!/usr/bin/env python3
"""IOOF Building (86001150), 208 N. Fifth St., Kingman.
Evidence: 1912 IOOF Building, Mission Revival influence, 2 stories, reinforced concrete/stucco, flat roof with Mission Revival parapet, round-arched 2nd-story and rectangular 1st-story windows, central single entry flanked by discrete windows, pilasters and double string course along parapet, prism glass in arch of 2nd-story windows, crested pilaster caps (inventory pp.1-2, photo NE). Text not digitized.
MATCH: chosen idx1 score34.7 d5.3m area304.9, N-S rect 8.8x34.9 fitting 25x105ft plan fronting Fifth St; top candidate a58dc4 (E-W 35.8x10, name-sim Shift Training) rejected wrong orientation/building. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 8.8m at -13.6deg, v depth 32.0m, front facade at +v; openings only on modelled walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001150"; NAME='IOOF Building'; GERS="491d3224-8653-40ae-bf35-bacb6bf47627"
ANG=-13.58; EAVE=7.0; TOTAL=8.95; W=8.8; D=32.0; CU=0.0; CV=0.0
WALL=[0.92, 0.87, 0.74, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.23,0.25,0.27,1]; TEXTURE="stucco"
ANCHOR=(-114.05075390,35.18973900)
FOOTPRINTS=[
 {'gersId': '491d3224-8653-40ae-bf35-bacb6bf47627', 'version': 1, 'outline': [[-114.0506805, 35.1898542], [-114.0507741, 35.1898725], [-114.050864, 35.1895662], [-114.0507704, 35.1895479], [-114.0506805, 35.1898542]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000e0826c593e835cc00e0176244d984140f7be02e23f835cc073f4f8bd4d984140cd22145b41835cc0a8b68ab443984140b6e67dd23f835cc043c3071b43984140e0826c593e835cc00e0176244d984140",-114.05075390,35.18973900)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (flat roof, 2 floor(s))
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.box(U0-0.15,U1+0.15,V0-0.15,V1+0.15,EAVE-0.25,EAVE+0.15,mat='roof'); s.band(U0,U1,V0,V1,EAVE-0.55,EAVE-0.25,mat='trim',off=0.07)
    # Stage 2: openings/features on modelled walls (front bays [0.25, 0.75], door t=0.5, 6 side bays/floor)
    s.win(F,0.25,0.95,0.95,2.60,'arch')
    s.win(F,0.75,0.95,0.95,2.60,'arch')
    s.win(Lf,0.14,0.9,0.95,2.60,'arch')
    s.win(Lf,0.29,0.9,0.95,2.60,'arch')
    s.win(Lf,0.43,0.9,0.95,2.60,'arch')
    s.win(Lf,0.57,0.9,0.95,2.60,'arch')
    s.win(Lf,0.71,0.9,0.95,2.60,'arch')
    s.win(Lf,0.86,0.9,0.95,2.60,'arch')
    s.win(Rt,0.14,0.9,0.95,2.60,'arch')
    s.win(Rt,0.29,0.9,0.95,2.60,'arch')
    s.win(Rt,0.43,0.9,0.95,2.60,'arch')
    s.win(Rt,0.57,0.9,0.95,2.60,'arch')
    s.win(Rt,0.71,0.9,0.95,2.60,'arch')
    s.win(Rt,0.86,0.9,0.95,2.60,'arch')
    s.win(Bk,0.3,0.9,0.95,2.60,'arch'); s.win(Bk,0.7,0.9,0.95,2.60,'arch')
    s.win(F,0.25,0.95,4.45,6.10,'arch')
    s.win(F,0.75,0.95,4.45,6.10,'arch')
    s.win(Lf,0.14,0.9,4.45,6.10,'arch')
    s.win(Lf,0.29,0.9,4.45,6.10,'arch')
    s.win(Lf,0.43,0.9,4.45,6.10,'arch')
    s.win(Lf,0.57,0.9,4.45,6.10,'arch')
    s.win(Lf,0.71,0.9,4.45,6.10,'arch')
    s.win(Lf,0.86,0.9,4.45,6.10,'arch')
    s.win(Rt,0.14,0.9,4.45,6.10,'arch')
    s.win(Rt,0.29,0.9,4.45,6.10,'arch')
    s.win(Rt,0.43,0.9,4.45,6.10,'arch')
    s.win(Rt,0.57,0.9,4.45,6.10,'arch')
    s.win(Rt,0.71,0.9,4.45,6.10,'arch')
    s.win(Rt,0.86,0.9,4.45,6.10,'arch')
    s.win(Bk,0.3,0.9,4.45,6.10,'arch'); s.win(Bk,0.7,0.9,4.45,6.10,'arch')
    s.win(F,0.5,1.15,0.25,2.55,'door')
    s.win(Bk,0.5,1.05,0.25,2.45,'door')
    # Stage 3: porch/features/materials refinement
    s.band(U0,U1,V0,V1,6.55,6.8,mat='trim',off=0.1)
    s.box(CU-1.6,CU+1.6,V1,V1+0.25,7.0,8.3,mat='wall')  # shaped Mission parapet crest
    s.win(F,0.5,1.0,4.6,6.3,'arch')
    s.band(U0,U1,V0,V1,0.0,0.45,mat='trim',off=0.05)  # foundation band
    # Stage 5 fix (judge largest discrepancy): front pilasters with crested caps, double string course, stepped shaped Mission parapet, rectangular 1st / arched 2nd windows
    for _u in (U0+0.25,-2.2,0.0,2.2,U1-0.25):  # Mission pilasters, front modelled wall
        s.box(_u-0.28,_u+0.28,V1-0.05,V1+0.32,0,EAVE+0.55,mat='trim')
        s.pyramid(_u,V1+0.14,0.42,0.3,EAVE+0.55,EAVE+1.15,mat='trim')  # crested cap
    s.band(U0,U1,V0,V1,6.15,6.42,mat='trim',off=0.14); s.band(U0,U1,V0,V1,6.55,6.82,mat='trim',off=0.14)  # double string course
    s.box(CU-2.3,CU+2.3,V1-0.1,V1+0.35,EAVE+0.2,EAVE+1.25,mat='wall')  # shaped Mission parapet
    s.pyramid(CU,V1+0.12,1.5,0.32,EAVE+1.25,EAVE+1.95,mat='wall')
    for _t in (0.25,0.75): s.win(F,_t,1.25,0.85,2.85,'rect')  # rectangular 1st-story windows
    s.win(F,0.5,1.35,4.35,6.35,'arch')  # round-arched 2nd-story centre, prism-glass arch
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 7.9m from inventory stories/form and photo proportion; Overture height not used as sole source.",photo_credit="NRHP nomination Photos PDF (Arizona inventory form)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
