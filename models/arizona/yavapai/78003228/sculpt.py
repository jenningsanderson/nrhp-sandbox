#!/usr/bin/env python3
"""Fisher/Goldwater House (78003228), 240 S. Cortez, Prescott, Arizona.
Evidence read/viewed: NPS nomination inventory Text PDF (physical description) + Photos PDF viewed in cache-az5-1. 1894 Queen Anne, large 2.5-story wood frame, asymmetrical, ~45ft wide x 60ft deep, complex hip/gable/conical roof, corner tower, bay windows, dormers, clapboard both stories, shingles in gable ends, string course/overhang at each floor, diamond panes second story, later aluminum siding. Photos PDF viewed (front/side from SE).
MATCH: Chosen 9fe6854e (score 24.9, dist 15.1m, area 265.5m2, front 14.1m=46ft x depth 20.5m incl porch/tower, west side S Cortez = even 240). Nearest f8ba55fb rejected: 476m2, 26m frontage, merged funeral-home-scale block north. identity_held dimension-convergence reassignment. Anchor = footprint ring vertex-mean (-112.46909395,34.53907480), never NRHP point [-112.46885041299998, 34.53915600000005].
Frame: u along front facade (W=14.06m), v depth (D=20.53m), front facade at +v, ANG=-90deg. Openings placed on modelled walls (porch/main-block walls inset from footprint bbox where noted), porches attached to those walls.
No procedural generator; explicit dimensions/features from evidence above. Unseen elevations follow documented rhythm; inference flagged in README."""
import math, sys
from pathlib import Path
REF="78003228"; NAME="Fisher/Goldwater House"; GERS="9fe6854e-ecc7-4932-be1f-2fe4d1989db9"
ANG=-90; EAVE=6.8; TOTAL=10.5; W=14.061; D=20.531
U0=-5.803; U1=8.257; V0=-11.760; V1=8.771
WALL=[0.88, 0.84, 0.76, 1]; ROOF=[0.38, 0.3, 0.24, 1]; ACCENT=[0.16, 0.2, 0.24, 1]; TEXTURE="clapboard"
ANCHOR=(-112.46909395,34.53907480)
FOOTPRINTS=[
 {'gersId': '9fe6854e-ecc7-4932-be1f-2fe4d1989db9', 'version': 2, 'outline': [[-112.4690613, 34.5390966], [-112.4690616, 34.5391273], [-112.4692222, 34.5391263], [-112.469221, 34.5390001], [-112.4689983, 34.5390015], [-112.4689993, 34.539097], [-112.4690613, 34.5390966]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000006fd4af19051e5cc041310d1e01454140cef3f11a051e5cc0bdf0941f02454140a9e38cbc071e5cc0ed743117024541402c6684b7071e5cc037058df4fd4441404b187211041e5cc05a7f4b00fe44414033d6a315041e5cc0942f6821014541406fd4af19051e5cc041310d1e01454140",-112.46909395,34.53907480)
T,_th=uv_transform(ANG)
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing/roof
    # front east=+v, u increases southward; tower at front/north corner (u-low)
    s.walls(U0+2.2,U1,V0,V1-1.6,0,EAVE)
    s.roof_hip(U0+2.2,U1,V0,V1-1.6,EAVE,TOTAL,3.0,over=0.45)
    s.roof_gable(U0+2.2,U0+8.2,V0+3.0,V1-1.6,EAVE-0.4,TOTAL-0.3,axis='v',over=0.35)  # cross gable, not collapsed into hip
    s.cyl(U0+2.0,V1-2.0,2.05,0,8.6,mat='wall',seg=12)  # corner tower
    s.cone(U0+2.0,V1-2.0,2.45,8.6,11.5,mat='roof',seg=12)
    s.box(U0+2.2,U1,V1-1.6,V1,0,0.35,mat='trim')  # porch deck strip
    # Stage 2: openings/features on modelled walls
    Fm=((U0+2.2,V1-1.6),(U1,V1-1.6))
    s.win(Fm,0.42,1.25,0.35,2.7,'door')
    for t in (0.14,0.72,0.92):
        s.win(Fm,t,1.15,0.95,2.8); s.win(Fm,t,1.1,4.0,6.2)
    s.win(Fm,0.42,1.1,4.0,6.2)
    for t in (0.25,0.55,0.85):
        s.win(Rt,t,0.95,1.0,2.8); s.win(Rt,t,0.95,4.0,6.1)
    s.win(Bk,0.4,0.95,4.0,6.1); s.win(Bk,0.65,1.05,0.3,2.5,'door')
    # tower windows front-facing segment
    s.win(((U0+0.4,V1-0.55),(U0+3.6,V1-0.55)),0.5,0.9,4.1,6.3)
    s.win(((U0+0.4,V1-0.55),(U0+3.6,V1-0.55)),0.5,0.85,6.9,8.3)
    # Stage 3: materials/refinement
    for u in (U0+4.6,U0+7.6,U0+10.6,U1-0.4):
        s.column(u,V1-0.25,0.35,3.3,0.12)
    s.box(U0+4.2,U1+0.1,V1-1.75,V1+0.12,3.3,3.55,mat='roof')  # porch roof attached to front wall
    s.rail(((U0+4.4,V1-0.15),(U1,V1-0.15)),0.35,1.15,n=11)
    # bay window south side wall
    s.box(U1-0.05,U1+0.75,V0+6.0,V0+9.2,0.35,6.4,mat='wall')
    s.win(((U1+0.75,V0+9.2),(U1+0.75,V0+6.0)),0.5,1.5,1.0,2.9)
    s.win(((U1+0.75,V0+9.2),(U1+0.75,V0+6.0)),0.5,1.5,4.1,6.1)
    s.band(U0+2.2,U1,V0,V1-1.6,3.35,3.62,mat='trim',off=0.09)  # floor string course
    s.band(U0+2.2,U1,V0,V1-1.6,6.5,6.8,mat='trim',off=0.09)
    s.dormer(U0+9.6,V1-3.6,'N',7.2,w=1.25,h=1.3,depth=1.4)
    s.steps(((U0,V1),(U1,V1)),0.48,w=2.2,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 10.5m from nomination stories/form + photo proportion; Overture height not used as eave.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
