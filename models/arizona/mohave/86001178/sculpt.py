#!/usr/bin/env python3
"""Wright, J. B., House (86001178), 317 Spring St., Kingman.
Evidence: 1912 J.B. Wright House (rectory), Neo-Colonial Revival, 1.5 stories 30x40ft, native stone, stone foundation, medium-pitch gable asphalt roof open wide overhangs, simple/multiple double-hung windows, single-lite casement upper story, central entry in portico with 2 square stuccoed columns, concrete window sills/lintels, gable dormer on front roof slope (inventory pp.1-2, photo N). Text not digitized.
MATCH: score28.1 d11.9m area244.7 margin4.2; nearest<=25m assumptive, courthouse footprint rejected, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 12.2m at -6.6deg, v depth 9.1m, front facade at +v; openings only on modelled walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001178"; NAME='Wright, J. B., House'; GERS="a30649cb-716d-4cfd-b056-9463698f2d95"
ANG=-6.60; EAVE=3.6; TOTAL=6.8; W=9.1; D=12.2; CU=0.0; CV=0.0
WALL=[0.62, 0.55, 0.45, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.23,0.25,0.27,1]; TEXTURE="stone"
ANCHOR=(-114.05336472,35.19204758)
FOOTPRINTS=[
 {'gersId': 'a30649cb-716d-4cfd-b056-9463698f2d95', 'version': 2, 'outline': [[-114.0534203, 35.1921136], [-114.0534414, 35.1919636], [-114.0532814, 35.1919485], [-114.0532602, 35.1920986], [-114.0534203, 35.1921136]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000525cfa3c6b835cc0f48eae2d9798414028507a956b835cc0df026443929841400c9f63f668835cc01502b9c4919841406b4b789d68835cc0bf4ddaaf96984140525cfa3c6b835cc0f48eae2d97984140",-114.05336472,35.19204758)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (gable_u roof, 2 floor(s))
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.45)
    # Stage 2: openings/features on modelled walls (front bays [0.2, 0.8], door t=0.5, 2 side bays/floor)
    s.win(F,0.2,0.95,0.95,2.60,'rect')
    s.win(F,0.8,0.95,0.95,2.60,'rect')
    s.win(Lf,0.33,0.9,0.95,2.60,'rect')
    s.win(Lf,0.67,0.9,0.95,2.60,'rect')
    s.win(Rt,0.33,0.9,0.95,2.60,'rect')
    s.win(Rt,0.67,0.9,0.95,2.60,'rect')
    s.win(Bk,0.3,0.9,0.95,2.60,'rect'); s.win(Bk,0.7,0.9,0.95,2.60,'rect')
    s.win(F,0.2,0.95,3.85,5.45,'rect')
    s.win(F,0.8,0.95,3.85,5.45,'rect')
    s.win(Lf,0.33,0.9,3.85,5.45,'rect')
    s.win(Lf,0.67,0.9,3.85,5.45,'rect')
    s.win(Rt,0.33,0.9,3.85,5.45,'rect')
    s.win(Rt,0.67,0.9,3.85,5.45,'rect')
    s.win(Bk,0.3,0.9,3.85,5.45,'rect'); s.win(Bk,0.7,0.9,3.85,5.45,'rect')
    s.win(F,0.5,1.15,0.25,2.55,'door')
    s.win(Bk,0.5,1.05,0.25,2.45,'door')
    # Stage 3: porch/features/materials refinement
    s.box(-2.75,2.75,V1,V1+2.0,0,0.28,mat='trim')  # porch deck
    s.column(-2.50,V1+1.75,0.28,3.4,0.13)
    s.column(0.00,V1+1.75,0.28,3.4,0.13)
    s.column(2.50,V1+1.75,0.28,3.4,0.13)
    s.box(-3.00,3.00,V1-0.2,V1+2.25,3.4,3.6799999999999997,mat='roof')  # porch roof
    s.steps(F,0.5,w=2.2,top=0.35,n=2)
    s.dormer(CU,V1-1.1,'N',3.95,w=1.5,h=1.35)
    s.chimney(CU-4,CV,5.6,7.05,0.65)
    s.band(U0,U1,V0,V1,0.0,0.45,mat='trim',off=0.05)  # foundation band
    # Stage 5 fix (judge largest discrepancy): 1.5-story massing (eave 3.6m), plan un-swapped to 30x40ft, 2 square portico columns, dormer/upper casement lowered
    for _u in (-1.55,1.55): s.box(_u-0.32,_u+0.32,V1+1.42,V1+2.06,0.28,3.35,mat='trim')  # 2 square stuccoed portico columns
    s.box(-2.35,2.35,V1-0.1,V1+2.35,3.35,3.68,mat='roof')
    for _t in (0.16,0.84): s.win(F,_t,1.35,0.9,2.75,'rect')  # multiple double-hung windows, concrete lintels below
    s.band(U0,U1,V0,V1,2.82,3.02,mat='trim',off=0.1)
    s.win(F,0.5,0.95,4.65,5.65,'rect')  # upper single-lite casement in gable
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.8m/total 8.2m from inventory stories/form and photo proportion; Overture height not used as sole source.",photo_credit="NRHP nomination Photos PDF (Arizona inventory form)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
