#!/usr/bin/env python3
"""House at 536 Park (86001146), 536 Park, Kingman.
Evidence: c.1906 Craftsman Bungalow, 1 story, wood clapboard, medium-pitch bracketed gable, open cut rafters, 1/1 double-hung discrete windows, central entry under gable porch on tapered columns/pedestals (not full porch), brick chimney; only wood-frame Craftsman bungalow of period with integrity (inventory pp.1-2, photo SW). Text not digitized.
MATCH: score33.6 d6.4m area150.5, margin2.2 over 73.6m2 neighbour; nearest<=25m assumptive, identity_held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 10.5m at -10.0deg, v depth 12.7m, front facade at +v; openings only on modelled walls.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="86001146"; NAME='House at 536 Park'; GERS="8a5caef8-5aed-4548-afcb-b9cba52d8571"
ANG=-10.00; EAVE=3.2; TOTAL=5.4; W=7.6; D=9.1; CU=0.0; CV=0.0
WALL=[0.85, 0.8, 0.7, 1]; ROOF=[0.32, 0.3, 0.28, 1]; ACCENT=[0.23,0.25,0.27,1]; TEXTURE="clapboard"
ANCHOR=(-114.05017009,35.18612851)
FOOTPRINTS=[
 {'gersId': '8a5caef8-5aed-4548-afcb-b9cba52d8571', 'version': 4, 'outline': [[-114.0500911, 35.18617], [-114.0501911, 35.1861844], [-114.0502037, 35.1861262], [-114.0502415, 35.1861316], [-114.050255, 35.1860686], [-114.0501171, 35.1860488], [-114.0500911, 35.18617]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000086144db134835cc087bf266bd49741403843bb5436835cc04083f2e3d4974140d868948936835cc0e1f6bafbd2974140bad91f2837835cc047600729d3974140795dbf6037835cc000e88b18d19741401a5e5a1e35835cc0e3ba7372d097414086144db134835cc087bf266bd4974140",-114.05017009,35.18612851)
T,_th=uv_transform(ANG)
U0=CU-W/2; U1=CU+W/2; V0=CV-D/2; V1=CV+D/2
F=((U0,V1),(U1,V1)); Bk=((U1,V0),(U0,V0)); Lf=((U0,V0),(U0,V1)); Rt=((U1,V1),(U1,V0))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (gable_v roof, 1 floor(s))
    s.walls(U0,U1,V0,V1,0,EAVE)
    s.roof_gable(U0,U1,V0,V1,EAVE,TOTAL,axis='v',over=0.45)
    # Stage 2: openings/features on modelled walls (front bays [0.22, 0.78], door t=0.5, 3 side bays/floor)
    s.win(F,0.22,0.95,1.00,2.70,'rect')
    s.win(F,0.78,0.95,1.00,2.70,'rect')
    s.win(Lf,0.25,0.9,1.00,2.70,'rect')
    s.win(Lf,0.50,0.9,1.00,2.70,'rect')
    s.win(Lf,0.75,0.9,1.00,2.70,'rect')
    s.win(Rt,0.25,0.9,1.00,2.70,'rect')
    s.win(Rt,0.50,0.9,1.00,2.70,'rect')
    s.win(Rt,0.75,0.9,1.00,2.70,'rect')
    s.win(Bk,0.3,0.9,1.00,2.70,'rect'); s.win(Bk,0.7,0.9,1.00,2.70,'rect')
    s.win(F,0.5,1.15,0.25,2.55,'door')
    s.win(Bk,0.5,1.05,0.25,2.45,'door')
    # Stage 3: porch/features/materials refinement
    s.box(-3.25,3.25,V1,V1+2.0,0,0.28,mat='trim')  # porch deck
    s.column(-3.00,V1+1.75,0.28,3.15,0.13)
    s.column(0.00,V1+1.75,0.28,3.15,0.13)
    s.column(3.00,V1+1.75,0.28,3.15,0.13)
    s.roof_gable(-3.25,3.25,V1-0.2,V1+2.2,3.15,4.3,axis='v',over=0.25)
    s.steps(F,0.5,w=2.2,top=0.35,n=2)
    s.chimney(U1-0.8,CV-2,4.2,6.0,0.65,mat='accent')
    s.brackets(F,3.15,n=8)
    s.band(U0,U1,V0,V1,0.0,0.45,mat='trim',off=0.05)  # foundation band
    # Stage 5 fix (judge largest discrepancy): model cut to 25x30ft cottage plan (footprint still ~2x, identity assumptive), tapered columns on pedestals, cut rafters, bolder brick chimney
    for _u in (-3.0,3.0):
        s.box(_u-0.42,_u+0.42,V1+1.35,V1+2.15,0.28,1.15,mat='accent')  # tapered-column pedestals
        s.box(_u-0.2,_u+0.2,V1+1.55,V1+1.95,1.15,3.15,mat='trim')
    s.brackets(F,3.18,n=9); s.brackets(Lf,3.18,n=8); s.brackets(Rt,3.18,n=8)  # open cut rafters
    s.chimney(U1-0.7,CV-1.5,4.0,6.1,0.85,mat='accent')  # brick chimney, bolder
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.2m/total 5.4m from inventory stories/form and photo proportion; Overture height not used as sole source.",photo_credit="NRHP nomination Photos PDF (Arizona inventory form)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
