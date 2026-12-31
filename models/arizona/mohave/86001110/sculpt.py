#!/usr/bin/env python3
"""Anderson, Max J., House (86001110), 523 Pine St., Kingman.
Evidence: 1927 Period Revival (English influence) stone house 50x40ft, gable shingle roof boxed/open eaves, multi-light double-hung+casement, entry recessed under front gable-roof porch, rear hip-roof porch, 2 stone chimneys, stone foundation/rock wall. Text PDF not digitized; inventory form+photo in Photos PDF read/viewed.
MATCH: Nearest 12.9m2 shed at 25.7m explicitly rejected (size). Chosen 233.3m2 (18.9x13.4m, house+porches vs 50x40ft) dist31.1m score8.9: reassignment by size/address convergence only, identity_held strongly; no candidate >=34 or <=25m. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 18.9m at -31.3deg, v depth 13.4m, front facade at +v unless noted in stage-3 comments.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001110"; NAME="Anderson, Max J., House"; GERS="c1fdc8b8-f197-4c20-a735-e1021b9bc20f"
ANG=-31.3; EAVE=3.8; TOTAL=6.2; W=18.9; D=13.4
WALL=[0.6, 0.55, 0.48, 1]; ROOF=[0.42, 0.38, 0.35, 1]; ACCENT=[0.3, 0.26, 0.22, 1]; TEXTURE="stone"
ANCHOR=(-114.04949610,35.19212692)
FOOTPRINTS=[
 {'gersId': 'c1fdc8b8-f197-4c20-a735-e1021b9bc20f', 'version': 2, 'outline': [[-114.0494867, 35.192178], [-114.0494914, 35.1921717], [-114.0495753, 35.1922138], [-114.0496483, 35.1921166], [-114.0494887, 35.1920366], [-114.0494503, 35.1920877], [-114.0494337, 35.1920793], [-114.0493944, 35.1921317], [-114.0494867, 35.192178]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000918543ca2a835cc05e81e84999984140ba1bfadd2a835cc0be5b0f15999841401f0ce13d2c835cc0816b38769a984140543310702d835cc06502d946979841406101a7d22a835cc04951c2a794984140c15197312a835cc060bb6a54969841407f34f7eb29835cc08adef30d96984140c126214729835cc02f0384c597984140918543ca2a835cc05e81e84999984140",-114.04949610,35.19212692)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.4)
    # Stage 2: openings/features (on modelled walls)
    s.win(F,0.22,1.1,1.0,2.8,'rect')
    s.win(F,0.78,1.1,1.0,2.8,'rect')
    s.win(F,0.5,1.15,0.25,2.45,'door')
    s.win(Lf,0.25,1.1,1.0,2.8,'rect')
    s.win(Lf,0.5,1.1,1.0,2.8,'rect')
    s.win(Lf,0.75,1.1,1.0,2.8,'rect')
    s.win(Rt,0.25,1.1,1.0,2.8,'rect')
    s.win(Rt,0.5,1.1,1.0,2.8,'rect')
    s.win(Rt,0.75,1.1,1.0,2.8,'rect')
    s.win(Bk,0.33,1.1,1.0,2.8,'rect')
    s.win(Bk,0.67,1.1,1.0,2.8,'rect')
    # Stage 3: materials/refinement + documented features
    s.box(-2.6,2.6,D2,D2+2.0,0,0.3,mat='trim'); s.roof_gable(-2.6,2.6,D2-0.2,D2+2.1,3.15,4.35,axis='v',over=0.2)  # front gable porch
    for u in (-2.3,2.3): s.column(u,D2+1.85,0.3,3.15,0.16,mat='accent')
    s.roof_hip(-3.4,3.4,-D2-2.0,-D2+0.2,2.95,3.8,1.4,over=0.15)  # rear hip porch roof
    s.chimney(-5.5,0,4.8,6.8,0.8); s.chimney(5.5,0,4.8,6.8,0.8)  # 2 stone chimneys
    s.steps(F,0.5,w=2.0,top=0.3,n=2)
    # Stage 5 fix: documented stone-house identity strengthened (identity still held)
    for h in (1.0,2.0,3.0): s.band(-W2,W2,-D2,D2,h,h+0.16,mat='accent',off=0.05)  # uncoursed stone bands
    s.band(-W2,W2,-D2,D2,0,0.6,mat='accent',off=0.12)  # stone foundation
    for sx in (-1,1): s.box(sx*2.6-0.25,sx*2.6+0.25,D2,D2+2.0,0.3,3.15,mat='wall')  # recessed entry porch cheeks
    s.win(F,0.5,1.25,0.3,2.75,'door')
    for t in (0.16,0.3,0.7,0.84): s.win(F,t,0.95,1.05,2.85)  # multi-light rhythm
    s.box(-W2+0.5,W2-0.5,D2+3.1,D2+3.45,0,0.85,mat='accent')  # rock yard wall
    s.brackets(F,3.75,n=12)  # open eaves
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.8m/total 6.2m from nomination form stories + photo proportion; Overture height 5.033876419067383 not relied on.",photo_credit="NRHP nomination Photos PDF / inventory form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
