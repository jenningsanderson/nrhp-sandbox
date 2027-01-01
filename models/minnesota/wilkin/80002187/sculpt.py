#!/usr/bin/env python3
"""Peet, David N., Farmstead (80002187), CR 32, Wolverton.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-mn12).
1902 frame Queen Anne farmhouse, irregular plan, octagonal corner tower with flared conical roof, first-floor bay, Palladian window in front gable, sunburst open gable over screened front porch, two stories, stone basement (photo: white clapboard, tall conical tower, gabled wings, bay windows). Barn/silo/windmill are separate structures.
MATCH: Point-in GERS b93b8eb8 score90 area380m2; 571m2 northern rectangle is the barn (rejected), small eastern shed rejected. House footprint oversize/merged with porch/bays, modelled at house scale inside it.
Chosen GERS b93b8eb8-7ff6-49c2-9b3c-f08b0cb82ee7 v4 score 90.0 dist 0.0m area 380.1m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 15.5m at 180deg, v depth 12.5m, front facade at +v, centre offset (-2.14,0.48).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80002187"; NAME='Peet, David N., Farmstead'; GERS="b93b8eb8-7ff6-49c2-9b3c-f08b0cb82ee7"
ANG=180; EAVE=6.8; TOTAL=10.6; W=15.5; D=12.5; CU=-2.14; CV=0.48
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.18, 0.18, 0.2, 1]; ACCENT=[0.18, 0.18, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-96.64557100,46.61734133)
FOOTPRINTS=[
 {'gersId': 'b93b8eb8-7ff6-49c2-9b3c-f08b0cb82ee7', 'version': 4, 'outline': [[-96.645378, 46.617234], [-96.645385, 46.61735], [-96.645627, 46.617343], [-96.645634, 46.617449], [-96.645708, 46.617447], [-96.645694, 46.617225], [-96.645378, 46.617234]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000b4e386df4d2958c059fd1186014f47400e15e3fc4d2958c0c2172653054f4740899ae8f3512958c00fb56d18054f4740e2cb4411522958c055f99e91084f4740ffb0a547532958c0b401d880084f47404d4eed0c532958c005a3923a014f4740b4e386df4d2958c059fd1186014f4740",-96.64557100,46.61734133)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing; Stage 2: openings/features; Stage 3: materials/refinement (folded, final only)

    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL-1.2,axis='u',over=0.4)
    s.roof_gable(U0,U0+7,V0,V1,EAVE,TOTAL-0.6,axis='v',over=0.35)
    # octagonal corner tower front-left
    tx,ty=U0+2.2,V1-0.6
    s.cyl(tx,ty,2.05,0,8.6,mat='wall',seg=8); s.cone(tx,ty,2.55,8.6,12.4,seg=8)
    s.column(tx,ty,12.4,13.1,0.05,mat='trim')
    for t in (0.38,0.58,0.8):
        s.win(F,t,1.05,1.1,3.4); s.win(F,t,1.05,4.5,6.4)
    s.win(F,0.3,1.4,0.25,3.1,'door')
    s.win(F,0.16,1.0,4.5,6.4); s.win(F,0.16,1.0,1.1,3.4)
    for seg in (Lf,Rt,Bk):
        for t in (0.3,0.6,0.88):
            s.win(seg,t,1.0,1.1,3.4); s.win(seg,t,1.0,4.5,6.4)
    s.win(Lf,0.5,1.3,7.4,9.0,'arch')  # Palladian gable window approx
    # screened front porch + bay
    s.box(U0+3.5,U1-1,V1,V1+2.2,0.5,0.75,mat='trim'); s.roof_shed_v(U0+3.5,U1-1,V1,V1+2.3,3.7,3.2,over=0.12)
    for u in (U0+4,U0+7,U0+10,U1-1.4): s.column(u,V1+2.05,0.75,3.25,0.11)
    s.cyl(U1-1.2,V1-3.5,1.7,0,3.6,mat='wall',seg=8); s.cone(U1-1.2,V1-3.5,1.95,3.6,4.7,seg=8)
    s.chimney(3.0,-1.5,8.2,10.8,0.75)
    s.band(U0,U1,V0,V1,0,0.8,mat='trim',off=0.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 10.6m from nomination storeys/form + photo proportion; Overture height None noted not solely relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
