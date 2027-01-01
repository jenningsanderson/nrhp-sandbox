#!/usr/bin/env python3
"""Wedge, Dr. Albert C., House (86001332), 216 W. Fountain St., Albert Lea.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-mn12).
Dr Albert C. Wedge House, shingle-style Queen Anne 2.5 stories, clapboard + stagger-butt/fish-scale shingles, rusticated sandstone foundation, asphalt complicated gabled roof, semicircular 2-story west bay, 2-story round shingled east tower with bellcast roof, 1-story angled flat-roof west-front bay, 2nd story projecting over offset-east front entrance, open raised platform porch, small 2nd-story front porch, half-timber/plaster simulation under front 2nd windows, varied Queen Anne windows (photo: round tower, arched porch, gables).
MATCH: GERS 5e7448d0 score36.6 dist3.4m area122m2; margin 12.5. Height 8.17m in Overture consistent with 2.5 stories + tower.
Chosen GERS 5e7448d0-5aca-4b96-b822-0da8ae3e3001 v2 score 36.6 dist 3.4m area 122.4m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 14.6m at 180deg, v depth 8.5m, front facade at +v, centre offset (-1.08,1.25).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="86001332"; NAME='Wedge, Dr. Albert C., House'; GERS="5e7448d0-5aca-4b96-b822-0da8ae3e3001"
ANG=180; EAVE=7.2; TOTAL=10.8; W=14.6; D=8.5; CU=-1.08; CV=1.25
WALL=[0.84, 0.78, 0.66, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92, 0.9, 0.84, 1]; TEXTURE="shingle"
ANCHOR=(-93.36981987,43.65183032)
FOOTPRINTS=[
 {'gersId': '5e7448d0-5aca-4b96-b822-0da8ae3e3001', 'version': 2, 'outline': [[-93.3698467, 43.6518528], [-93.3698967, 43.6518529], [-93.3698968, 43.6517806], [-93.3697162, 43.6517805], [-93.3697161, 43.6518575], [-93.3698467, 43.6518576], [-93.3698467, 43.6518528]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000025427e91ab5757c02ce79ce96fd345407e593563ac5757c0c1a673ea6fd3454049b9a063ac5757c06995f48b6dd345404af3226ea95757c0d4d51d8b6dd345408093b76da95757c07f130a1170d3454025427e91ab5757c014d3e01170d3454025427e91ab5757c02ce79ce96fd34540",-93.36981987,43.65183032)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing; Stage 2: openings/features; Stage 3: materials/refinement (folded, final only)

    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL-0.8,axis='u',over=0.45)
    s.roof_gable(U0,U0+6,V0,V1,EAVE-0.4,TOTAL-1.6,axis='v',over=0.35)
    # round east tower (u- when facing south)
    tx,ty=U0+1.5,V1-1.2
    s.cyl(tx,ty,1.9,0,8.4,mat='wall',seg=14); s.cone(tx,ty,2.45,8.4,10.9,seg=14)
    s.win(F,0.12,0.95,4.6,6.7); s.win(F,0.12,0.95,1.2,3.5)
    # semicircular west bay (u+)
    s.cyl(U1-0.6,0,1.8,0,6.6,mat='wall',seg=12); s.cone(U1-0.6,0,2.05,6.6,7.7,seg=12)
    for t in (0.34,0.55,0.78):
        s.win(F,t,1.1,1.15,3.5); s.win(F,t,1.1,4.6,6.7)
    s.win(F,0.42,1.45,0.2,3.25,'door')
    s.win(F,0.62,0.95,8.0,9.5,'arch')
    for seg in (Lf,Rt,Bk):
        for t in (0.3,0.62,0.88):
            s.win(seg,t,1.0,1.15,3.5); s.win(seg,t,1.0,4.6,6.7)
    # raised platform porch, no roof, + upper porch rail
    s.box(U0+3.2,U1-0.5,V1,V1+2.3,0.75,1.0,mat='trim')
    s.rail(((U0+3.3,V1+2.2),(U1-0.6,V1+2.2)),1.0,1.95,n=12)
    s.box(U0+4.5,U0+8.5,V1,V1+1.5,4.15,4.35,mat='trim')
    s.rail(((U0+4.6,V1+1.45),(U0+8.4,V1+1.45)),4.35,5.25,n=8)
    s.chimney(2.5,-1.8,8.4,11.0,0.8)
    s.steps(F,0.42,w=2.2,top=0.9,n=4)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 10.8m from nomination storeys/form + photo proportion; Overture height 8.17334270477295 noted not solely relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
