#!/usr/bin/env python3
"""Central Platoon School (01001194), 411 Clayton St., Brush.
Evidence (text+photos): Tan brick school L/I-plan, 2-story classroom center truncated hip clay-tile roof, flat parapet gym/auditorium wings, terra-cotta belt/frieze/cornice, tall brick chimney, 5-bay main facade arched terra-cotta entry, multi-light sash. Photo1 viewed. Footprint includes additions.
MATCH: candidate#0 score90.0 dist0.0m area2451m2 name=None evidence=['point-in-footprint', 'dist 0.0m']; problem: merged school+additions footprint 2451m2; modelled original massing. Anchor=footprint ring vertex-mean, never NRHP point.
Frame: u width 52m at 115.4deg, v depth 24m, front facade at +v (street side inference where not documented).
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='01001194'; NAME='Central Platoon School'; GERS='dd26808e-5c3d-406b-81cb-e5adf29e6d4c'
ANG=115.4; EAVE=8.4; TOTAL=10.4; W=52; D=24
WALL=[0.76, 0.62, 0.44, 1]; ROOF=[0.55, 0.35, 0.25, 1]; ACCENT=[0.92,0.90,0.84,1]; TEXTURE='brick'
ANCHOR=(-103.62269812307692, 40.25790855384616)
FOOTPRINTS=[{"gersId":'dd26808e-5c3d-406b-81cb-e5adf29e6d4c',"version":2,"outline":[[-103.6226173, 40.2582277], [-103.6229593, 40.2582248], [-103.6229575, 40.2581021], [-103.6228952, 40.2581027], [-103.6228888, 40.2576656], [-103.6229501, 40.2576651], [-103.6229481, 40.2575284], [-103.6221727, 40.2575351], [-103.6221748, 40.2576741], [-103.6226364, 40.2576701], [-103.6226427, 40.2580938], [-103.6226154, 40.258094], [-103.6226173, 40.2582277]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d000000205b3bf6d8e759c0ed35f39a0d2144404d0faf90dee759c011829f820d21444011532289dee759c0b443577d092144407735d483dde759c031c15f8209214440dc42fc68dde759c0f1a6b62ffb2044408ea2186adee759c008e9842bfb204440be26b561dee759c046e5cbb0f6204440b2bd71add1e759c03a0900e9f62044404d9940b6d1e759c05c430477fb20444026d35746d9e759c01a547655fb204440f665c460d9e759c07226b737092144401a3f43eed8e759c09ca5643909214440205b3bf6d8e759c0ed35f39a0d214440',-103.62269812307692,40.25790855384616)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_hip(-W2,W2,-D2,D2,EAVE,TOTAL,6.7,over=0.45)
    # Stage 2: openings/features
    for t in [0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929]:
        if not (t==0.5 and 0==0): s.win(F,t,1.15,0.9,3.32,'rect')
        s.win(Bk,t,1.05,0.9,3.32,'rect')
    for t in [0.083, 0.25, 0.417, 0.583, 0.75, 0.917]: s.win(Lf,t,1.0,0.9,3.32,'rect'); s.win(Rt,t,1.0,0.9,3.32,'rect')
    for t in [0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929]:
        if not (t==0.5 and 1==0): s.win(F,t,1.15,4.8,7.22,'rect')
        s.win(Bk,t,1.05,4.8,7.22,'rect')
    for t in [0.083, 0.25, 0.417, 0.583, 0.75, 0.917]: s.win(Lf,t,1.0,4.8,7.22,'rect'); s.win(Rt,t,1.0,4.8,7.22,'rect')
    s.win(F,0.5,1.7,0.12,2.75,'door')
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.5,EAVE,mat='trim',off=0.09)  # cornice/parapet band
    s.band(-W2,W2,-D2,D2,0.0,0.55,mat='trim',off=0.07)  # foundation/watertable
    s.band(-W2,W2,-D2,D2,3.9,4.12,mat='trim',off=0.06)  # belt course
    s.steps(F,0.5,w=2.6,top=0.55,n=4)
    s.chimney(14.6,0,EAVE-0.4,TOTAL+0.9,0.85)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 8.4m/total 10.4m from nomination stories/form + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
