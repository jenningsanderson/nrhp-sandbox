#!/usr/bin/env python3
"""Kayser, George R., House (86001151), 604 E. Oak St., Kingman.
Evidence: c.1911 George R. Kayser House, Neo-Colonial Revival, 2 stories 60ft wide, wood clapboard, shingles on dormers, hip shingle roof boxed eaves, leaded-glass front windows, 1/1 paired/discrete, central original door, complete wraparound verandah on wood columns, lattice below porches, dormers on each roof slope with gablets front/rear, concrete chimney (inventory pp.1-2, photo S). Text not digitized.
MATCH: score51.1 d5.5m area278.3 named George R. Kayser House, margin16.4. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 18.3m at 73.0deg, v depth 14.7m, front facade at +v; openings only on modelled walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001151"; NAME='Kayser, George R., House'; GERS="863a4ab7-f90b-4d0b-85c4-351fb65e4f44"
ANG=72.96; EAVE=6.4; TOTAL=9.0; W=18.3; D=14.7; CU=0.0; CV=0.0
WALL=[0.85, 0.8, 0.7, 1]; ROOF=[0.42, 0.33, 0.26, 1]; ACCENT=[0.23,0.25,0.27,1]; TEXTURE="clapboard"
ANCHOR=(-114.04889340,35.18983684)
FOOTPRINTS=[
 {'gersId': '863a4ab7-f90b-4d0b-85c4-351fb65e4f44', 'version': 2, 'outline': [[-114.0489306, 35.1899179], [-114.0489918, 35.1897536], [-114.0488376, 35.1897153], [-114.0487764, 35.1898795], [-114.0489306, 35.1899179]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000084b1cfad21835cc066b6d03a4f9841406bb180ae22835cc02e2691d8499841402bb4bd2720835cc0828648974898414043b40c271f835cc02657b1f84d98414084b1cfad21835cc066b6d03a4f984140",-114.04889340,35.18983684)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (hip roof, 2 floor(s))
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,inset=min(W,D)*0.32,over=0.45)
    # Stage 2: openings/features on modelled walls (front bays [0.16, 0.34, 0.66, 0.84], door t=0.5, 3 side bays/floor)
    s.win(F,0.16,0.95,0.95,2.60,'rect')
    s.win(F,0.34,0.95,0.95,2.60,'rect')
    s.win(F,0.66,0.95,0.95,2.60,'rect')
    s.win(F,0.84,0.95,0.95,2.60,'rect')
    s.win(Lf,0.25,0.9,0.95,2.60,'rect')
    s.win(Lf,0.50,0.9,0.95,2.60,'rect')
    s.win(Lf,0.75,0.9,0.95,2.60,'rect')
    s.win(Rt,0.25,0.9,0.95,2.60,'rect')
    s.win(Rt,0.50,0.9,0.95,2.60,'rect')
    s.win(Rt,0.75,0.9,0.95,2.60,'rect')
    s.win(Bk,0.3,0.9,0.95,2.60,'rect'); s.win(Bk,0.7,0.9,0.95,2.60,'rect')
    s.win(F,0.16,0.95,4.15,5.80,'rect')
    s.win(F,0.34,0.95,4.15,5.80,'rect')
    s.win(F,0.66,0.95,4.15,5.80,'rect')
    s.win(F,0.84,0.95,4.15,5.80,'rect')
    s.win(Lf,0.25,0.9,4.15,5.80,'rect')
    s.win(Lf,0.50,0.9,4.15,5.80,'rect')
    s.win(Lf,0.75,0.9,4.15,5.80,'rect')
    s.win(Rt,0.25,0.9,4.15,5.80,'rect')
    s.win(Rt,0.50,0.9,4.15,5.80,'rect')
    s.win(Rt,0.75,0.9,4.15,5.80,'rect')
    s.win(Bk,0.3,0.9,4.15,5.80,'rect'); s.win(Bk,0.7,0.9,4.15,5.80,'rect')
    s.win(F,0.5,1.15,0.25,2.55,'door')
    s.win(Bk,0.5,1.05,0.25,2.45,'door')
    # Stage 3: porch/features/materials refinement
    s.box(-9.15,9.15,V1,V1+2.0,0,0.28,mat='trim')  # porch deck
    s.column(-8.90,V1+1.75,0.28,3.4,0.13)
    s.column(-6.68,V1+1.75,0.28,3.4,0.13)
    s.column(-4.45,V1+1.75,0.28,3.4,0.13)
    s.column(-2.22,V1+1.75,0.28,3.4,0.13)
    s.column(0.00,V1+1.75,0.28,3.4,0.13)
    s.column(2.22,V1+1.75,0.28,3.4,0.13)
    s.column(4.45,V1+1.75,0.28,3.4,0.13)
    s.column(6.68,V1+1.75,0.28,3.4,0.13)
    s.column(8.90,V1+1.75,0.28,3.4,0.13)
    s.box(-9.40,9.40,V1-0.2,V1+2.25,3.4,3.6799999999999997,mat='roof')  # porch roof
    s.box(U1,U1+1.8,V0+1,V1+2.0,0,0.28,mat='trim'); s.box(U1-0.2,U1+2.0,V0+0.8,V1+2.25,3.4,3.6799999999999997,mat='roof')  # wraparound side verandah
    s.column(U1+1.55,-5.35,0.28,3.4,0.13)
    s.column(U1+1.55,0.00,0.28,3.4,0.13)
    s.column(U1+1.55,6.35,0.28,3.4,0.13)
    s.steps(F,0.5,w=2.2,top=0.35,n=2)
    s.dormer(CU-4,V1-1.2,'N',6.9,w=1.4,h=1.4)
    s.dormer(CU+4,V1-1.2,'N',6.9,w=1.4,h=1.4)
    s.dormer(CU,V0+1.2,'S',6.9,w=1.4,h=1.4)
    s.chimney(CU+5,CV,7.8,9.4,0.7)
    s.band(U0,U1,V0,V1,0.0,0.45,mat='trim',off=0.05)  # foundation band
    # Stage 5 fix (judge largest discrepancy): verandah completed on both sides with square columns and lattice skirt; leaded-glass front windows enlarged
    s.box(U0-1.9,U0,V0+0.8,V1+2.0,0,0.28,mat='trim')  # complete wraparound verandah, other side
    s.box(U0-2.15,U0+0.2,V0+0.55,V1+2.25,3.4,3.68,mat='roof')
    for _v in (V0+1.2,0.0,V1+1.6): s.box(U0-1.82,U0-1.5,_v-0.16,_v+0.16,0.28,3.4,mat='trim')
    for _u in (-8.9,-6.68,-4.45,-2.22,0.0,2.22,4.45,6.68,8.9): s.box(_u-0.17,_u+0.17,V1+1.58,V1+1.92,0.28,3.4,mat='trim')
    s.box(-9.15,9.15,V1+1.72,V1+1.98,0.28,0.95,mat='accent')  # lattice below front porch
    for _t in (0.16,0.34,0.66,0.84): s.win(F,_t,1.3,0.9,2.75,'rect')  # leaded-glass front windows, enlarged
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.4m/total 9.0m from inventory stories/form and photo proportion; Overture height not used as sole source.",photo_credit="NRHP nomination Photos PDF (Arizona inventory form)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
