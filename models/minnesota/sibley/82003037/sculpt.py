#!/usr/bin/env python3
"""Poehler, August F., House (82003037), 700 Main St., Henderson.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (cache-mn12).
1883-84 Queen Anne by George Pass, large brick 2.5-story irregular-plan house + 1-story summer kitchen west, high gabled roofs, towering fluted chimneys, rectilinear+arched windows, half/quarter-round gable windows, angled 2-story SE bay flanked by entries, stone sills, checkerboard frieze under bracketed cornice, wraparound SE porch (photo: white-railed porch, tall chimney, kitchen wing left/west).
MATCH: Point-in GERS 60b0f0a3 score90 but same point as old courthouse (duplicate NRHP point); west complex is Poehler per text (courthouse east) and photo summer-kitchen wing. Footprint 850m2/52m long is merged/oversize, so main house+kitchen modelled at documented scale inside it, footprintProblem too-big expected. Identity held.
Chosen GERS 60b0f0a3-5a10-4c76-b09a-7a27ecfe52f2 v2 score 90.0 dist 0.0m area 849.8m2.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u width 17.0m at 180deg, v depth 15.0m, front facade at +v, centre offset (-0.0,-6).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82003037"; NAME='Poehler, August F., House'; GERS="60b0f0a3-5a10-4c76-b09a-7a27ecfe52f2"
ANG=180; EAVE=7.6; TOTAL=11.8; W=17.0; D=15.0; CU=-0.0; CV=-6
WALL=[0.55, 0.32, 0.25, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.92, 0.9, 0.84, 1]; TEXTURE="brick"
ANCHOR=(-93.90954520,44.52836576)
FOOTPRINTS=[
 {'gersId': '60b0f0a3-5a10-4c76-b09a-7a27ecfe52f2', 'version': 2, 'outline': [[-93.9093967, 44.5283788], [-93.9094585, 44.5286065], [-93.9096704, 44.5285772], [-93.9096098, 44.5283542], [-93.9096936, 44.5283426], [-93.9096371, 44.5281344], [-93.9094201, 44.5281644], [-93.9094754, 44.528368], [-93.9093967, 44.5283788]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000c865378e337a57c02af3a0eaa14346406ea46c91347a57c0fdf9b660a9434640e988320a387a57c0a4b4ed6aa8434640c0c7050c377a57c025da441ca14346405a58816b387a57c0b40af6baa04346409cee867e377a57c040f273e899434640cef45cf0337a57c0ab741ce49a4346400fe14ed8347a57c060200890a1434640c865378e337a57c02af3a0eaa1434640",-93.90954520,44.52836576)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing; Stage 2: openings/features; Stage 3: materials/refinement (folded, final only)

    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='u',over=0.4)
    s.roof_gable(U0+1,U0+7,V0,V1,EAVE-0.4,TOTAL-0.8,axis='v',over=0.35)
    # summer kitchen west (u+ side when facing south)
    s.walls(U1-0.2,U1+6.5,V0+1.5,V1-2.5,0,3.6); s.roof_gable(U1-0.2,U1+6.5,V0+1.5,V1-2.5,3.6,5.6,axis='u',over=0.3)
    for t in (0.16,0.38,0.62,0.84):
        s.win(F,t,1.05,1.1,3.3); s.win(F,t,1.05,4.4,6.9,'arch')
    s.win(F,0.5,1.5,0.25,3.2,'door')
    for seg in (Lf,Rt):
        for t in (0.25,0.55,0.85):
            s.win(seg,t,1.0,1.1,3.3); s.win(seg,t,1.0,4.4,6.9)
    s.win(F,0.5,0.9,8.3,9.5,'disc')
    s.band(U0,U1,V0,V1,7.25,7.6,mat='trim',off=0.08)
    # wraparound porch SE/front
    s.box(U0-0.2,U0+8.5,V1,V1+2.6,0.55,0.8,mat='trim')
    s.roof_shed_v(U0-0.2,U0+8.5,V1,V1+2.7,3.9,3.35,over=0.15)
    for u in (U0+0.3,U0+2.8,U0+5.4,U0+8.1): s.column(u,V1+2.45,0.8,3.4,0.13)
    s.rail(((U0,V1+2.55),(U0+8.4,V1+2.55)),0.8,1.65,n=14)
    s.chimney(1.5,0,9.2,12.6,1.0); s.chimney(-5.5,-1,8.8,11.8,0.9); s.chimney(U1+4.5,0,4.6,7.0,0.7)
    s.steps(F,0.22,w=2.2,top=0.65,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 11.8m from nomination storeys/form + photo proportion; Overture height 6.57619571685791 noted not solely relied on.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
