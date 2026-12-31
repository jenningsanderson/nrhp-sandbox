#!/usr/bin/env python3
"""Brown, Duff T., House (86001116), 524 E. Oak St., Kingman.
Evidence: 1911 Bungalow wood house 40x30ft, medium gable asphalt shingles open diagonal-cut eaves deep overhangs, wide clapboard/shingles flared base, 18/1 double-hung with sidelites paired+discrete, central entry, concrete porch 3 steps tapered wood columns on concrete posts+balustrades, low shed dormer front slope, stickwork/gable brackets/rafter ends, stone yard wall. Form address 541 E Oak vs NRHP 524 E Oak noted. Form+photo read/viewed.
MATCH: Nearest 233m2 dist9.9m score30.1 assumptive <=25m identity_held; footprint larger than 40x30ft (porch/garage merged likely). Church candidate rejected (name). Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 20.1m at 79.8deg, v depth 12.7m, front facade at +v unless noted in stage-3 comments.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001116"; NAME="Brown, Duff T., House"; GERS="c8ec88c5-8125-4312-b022-911402660fb6"
ANG=79.8; EAVE=3.9; TOTAL=6.4; W=20.1; D=12.7
WALL=[0.66, 0.6, 0.52, 1]; ROOF=[0.45, 0.42, 0.4, 1]; ACCENT=[0.32, 0.27, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-114.04939418,35.19051063)
FOOTPRINTS=[
 {'gersId': 'c8ec88c5-8125-4312-b022-911402660fb6', 'version': 4, 'outline': [[-114.0494888, 35.1904134], [-114.0493511, 35.1903933], [-114.0493194, 35.1905377], [-114.0493818, 35.1905468], [-114.0493743, 35.1905808], [-114.0494497, 35.1905918], [-114.0494888, 35.1904134]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000070000002c6112d32a835cc02edc5e775f9841406221849128835cc05270c2ce5e984140bc838e0c28835cc0d913138a639841402101481229835cc0c12d69d663984140d3f0d2f228835cc06d9f9ff3649841400213132f2a835cc061f1e54f659841402c6112d32a835cc02edc5e775f984140",-114.04939418,35.19051063)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-6.1,D2),(6.1,D2)); Bk=((6.1,-4.55),(-6.1,-4.55)); Lf=((-6.1,-4.55),(-6.1,D2)); Rt=((6.1,D2),(6.1,-4.55))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-6.1,6.1,-4.55,D2,0,EAVE)  # documented 40x30ft core
    s.roof_gable(-6.1,6.1,-4.55,D2,EAVE,TOTAL,axis='u',over=0.45)
    # Stage 2: openings/features (on modelled walls)
    s.win(F,0.2,1.2,1.05,2.95,'rect')
    s.win(F,0.8,1.2,1.05,2.95,'rect')
    s.win(F,0.5,1.15,0.25,2.45,'door')
    s.win(Lf,0.25,1.2,1.05,2.95,'rect')
    s.win(Lf,0.5,1.2,1.05,2.95,'rect')
    s.win(Lf,0.75,1.2,1.05,2.95,'rect')
    s.win(Rt,0.25,1.2,1.05,2.95,'rect')
    s.win(Rt,0.5,1.2,1.05,2.95,'rect')
    s.win(Rt,0.75,1.2,1.05,2.95,'rect')
    s.win(Bk,0.33,1.2,1.05,2.95,'rect')
    s.win(Bk,0.67,1.2,1.05,2.95,'rect')
    # Stage 3: materials/refinement + documented features
    s.box(-5.6,5.6,D2,D2+2.1,0,0.55,mat='trim')  # concrete porch deck
    s.roof_shed_v(-5.9,5.9,D2-0.2,D2+2.3,3.75,3.15,over=0.2)  # porch roof under main eave
    for u in (-5.2,-2.2,2.2,5.2):
        s.box(u-0.32,u+0.32,D2+1.75,D2+2.05,0.55,1.55,mat='trim'); s.column(u,D2+1.9,1.55,3.25,0.14,mat='accent')
    s.rail(((-5.4,D2+2.0),(-1.0,D2+2.0)),0.55,1.35,n=8); s.rail(((1.0,D2+2.0),(5.4,D2+2.0)),0.55,1.35,n=8)
    s.box(-3.2,3.2,D2-1.7,D2-0.2,4.7,5.75,mat='wall'); s.roof_shed_v(-3.4,3.4,D2-1.9,D2-0.05,6.15,5.75,over=0.12)  # shed dormer
    s.win(F,0.5,2.6,4.85,5.6)
    s.steps(F,0.5,w=2.2,top=0.55,n=3)
    # Stage 5 fix: documented 40x30 core; merged remainder as low side volumes
    for sx in (-1,1):
        s.walls(min(sx*6.1,sx*W2),max(sx*6.1,sx*W2),-D2,D2,0,2.45,mat='wall')  # porch/garage merged volume, lowered
        s.roof_shed_u(min(sx*6.1,sx*W2),max(sx*6.1,sx*W2),-D2,D2,2.45,2.9,over=0.15)
    s.band(-6.1,6.1,-4.55,D2,0,0.75,mat='accent',off=0.14)  # flared shingle base
    for h in (1.4,2.2,3.0): s.band(-6.1,6.1,-4.55,D2,h,h+0.1,mat='accent',off=0.035)  # wide clapboard
    s.win(F,0.5,1.2,0.55,2.9,'door')
    for t in (0.36,0.64): s.win(F,t,0.55,0.85,2.85)  # sidelites
    for t in (0.14,0.24,0.76,0.86): s.win(F,t,0.85,1.0,2.85)  # 18/1 paired rhythm
    s.brackets(F,3.85,n=10)  # stickwork/rafter brackets
    for sx in (-1,1): s.box(sx*5.2-0.14,sx*5.2+0.14,D2-0.1,D2+0.35,3.1,4.3,mat='accent')  # gable stickwork
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.9m/total 6.4m from nomination form stories + photo proportion; Overture height 5.620297431945801 not relied on.",photo_credit="NRHP nomination Photos PDF / inventory form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
