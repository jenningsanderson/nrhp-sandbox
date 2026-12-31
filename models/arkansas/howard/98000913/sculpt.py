#!/usr/bin/env python3
"""Nashville Post Office (98000913), 220 N. Main St., Nashville.
Evidence: Nashville Post Office (1937-38): single-story blond brick Art Deco, flat roof, essentially square plan, projecting cornice + string course above fenestration, stepped recessed front fenestration; west front central single-leaf door + stairs/railings, single-pane transom window, flanking brick pilasters and two sets of 8/8 windows between pilasters, raised metal lettering band (not modelled); south 8/8, small 2/2, recessed panel, 2/2, two 8/8; east rear pair 8/8, loading dock with flat shed roof + door, brick chimney, pair 8/8; north four 8/8. Section 7 read in full.
MATCH: score 38.9, dist 26.1 m, area 316.9 m2, exact name 'Nashville Post Office' (name-sim 1.00), 17.5x18.1 m square fits nomination; nearer 1310.6 m2 footprint rejected (far too large, unnamed). Identity confident by name+size convergence despite point offset. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 17.5m at -0.3deg, v depth 18.1m.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="98000913"; NAME="Nashville Post Office"; GERS="648e66c5-75b5-471e-b128-046d10c9ea56"
ANG=-0.3; EAVE=5.0; TOTAL=5.6; W=17.5; D=18.1
WALL=[0.78, 0.66, 0.5, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.3, 0.28, 0.25, 1]; TEXTURE="brick"
ANCHOR=(-93.84678392,33.9452998)
FOOTPRINTS=[{'gersId': '648e66c5-75b5-471e-b128-046d10c9ea56', 'version': 5, 'outline': [[-93.8466896, 33.9452176], [-93.8466885, 33.9453812], [-93.8468783, 33.945382], [-93.8468793, 33.9452184], [-93.8466896, 33.9452176]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000041779329307657c043cdebe3fcf840408e59f624307657c06a204c4002f940404b8c0a41337657c0111d024702f94040334a3c45337657c0eac9a1eafcf8404041779329307657c043cdebe3fcf84040",-93.84678392,33.9452998)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
Nseg=((-W2,D2),(W2,D2)); Sseg=((W2,-D2),(-W2,-D2)); Wseg=((-W2,-D2),(-W2,D2)); Eseg=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.box(-W2,W2,-D2,D2,EAVE,TOTAL,mat='roof')
    # Stage 2
    s.win(Wseg,0.5,1.4,0.5,3.2,'door'); s.win(Wseg,0.5,1.4,3.4,4.3)
    for t in (0.18,0.32,0.68,0.82): s.win(Wseg,t,1.2,1.4,3.9)
    for t in (0.15,0.35,0.55,0.75,0.9): s.win(Sseg,t,1.1,1.4,3.9)
    for t in (0.18,0.38,0.62,0.82): s.win(Nseg,t,1.2,1.4,3.9)
    for t in (0.15,0.3,0.72,0.87): s.win(Eseg,t,1.2,1.4,3.9)
    s.win(Eseg,0.5,1.3,0.9,3.2,'door')
    # Stage 3
    for v in (-D2+1.2,-3.2,3.2,D2-1.2): s.box(-W2-0.28,-W2,v-0.35,v+0.35,0,EAVE,mat='wall')  # front pilasters
    s.band(-W2,W2,-D2,D2,4.55,5.0,mat='trim',off=0.14)  # cornice/string course
    s.box(W2,W2+2.4,-2.6,2.6,0,1.0,mat='trim'); s.roof_shed_u(W2,W2+2.4,-2.6,2.6,3.9,3.5)  # rear dock
    s.chimney(W2-0.5,4.6,4.5,6.8,0.85)
    s.steps(Wseg,0.5,w=2.4,top=0.55,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.0m/total 5.6m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Text PDF photo pages (Photos PDF placeholder)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
