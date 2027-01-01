#!/usr/bin/env python3
"""Hotchkiss Hotel (84000802), 101 Bridge St., Hotchkiss, Colorado.
Evidence: Section7+Photos: 1896-97 two-story flat-roof brick hotel, four-bay facade, storefronts bays3-4, segmental-arch tall narrow 2x2 windows, corbelled cornice, elaborate diapered parapet, painted signs.
MATCH: score90 point-in, margin52.4; 23.6x15.4m corner block.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 89.8deg, W=23.6m D=15.4m centred CU=-2.36 CV=0.03 (footprint extents); front facade N side.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="84000802"; NAME='Hotchkiss Hotel'; GERS="aa0a8e88-4d59-4356-9074-828a563c3ae2"
ANG=89.8; EAVE=7.6; TOTAL=8.4; W=23.6; D=15.4; CU=-2.36; CV=0.03
WALL=[0.62, 0.42, 0.34, 1]; ROOF=[0.35, 0.32, 0.3, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE="brick"
ANCHOR=(-107.71975414,38.79918912)
FOOTPRINTS=[
 {'gersId': 'aa0a8e88-4d59-4356-9074-828a563c3ae2', 'version': 1, 'outline': [[-107.7198426, 38.7992748], [-107.7198435, 38.7990612], [-107.7196665, 38.7990607], [-107.7196656, 38.7992743], [-107.7197525, 38.7992746], [-107.7198426, 38.7992748]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000060000002151b2e611ee5ac02b42fba24e6643403eaf78ea11ee5ac052c02ca347664340b76114040fee5ac06a02fb9e4766434099034e000fee5ac04384c99e4e664340b62dca6c10ee5ac001c34da14e6643402151b2e611ee5ac02b42fba24e664340",-107.71975414,38.79918912)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((W2+CU,D2+CV),(-W2+CU,D2+CV)); Bk=((-W2+CU,-D2+CV),(W2+CU,-D2+CV)); Lf=((W2+CU,-D2+CV),(W2+CU,D2+CV)); Rt=((-W2+CU,D2+CV),(-W2+CU,-D2+CV))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(CU-W2,CU+W2,CV-D2,CV+D2,0,EAVE)
    s.box(CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.15,EAVE,mat='roof')
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,EAVE-0.55,EAVE,mat='trim',off=0.12)

    # STAGE2 openings/features
    for t in (0.12,0.3,0.55,0.68,0.85,0.94):
        s.win(F,t,1.1,4.4,6.9,'arch')
    for t in (0.12,0.3):
        s.win(F,t,1.2,0.9,3.5,'arch')
    s.win(F,0.42,1.6,0.3,3.4,'door')
    for t in (0.62,0.88):
        s.win(F,t,2.6,0.5,3.5)
    for t in (0.25,0.5,0.75):
        s.win(Rt,t,1.1,1.1,3.5,'arch'); s.win(Rt,t,1.1,4.4,6.9,'arch')
        s.win(Bk,t,1.1,1.4,3.6,'arch'); s.win(Bk,t,1.1,4.6,6.8,'arch')
    # STAGE3 materials/refinement
    s.band(CU-W2,CU+W2,CV-D2,CV+D2,7.05,7.6,mat='trim',off=0.14)
    for u in [CU-W2+3+i*4.2 for i in range(5)]:
        s.box(u-1.5,u+1.5,CV+D2,CV+D2+0.16,7.65,8.25,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.6m/total 8.4m parapet from photo proportion; no Overture height.',photo_credit="NRHP nomination Photos/Text PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
