#!/usr/bin/env python3
"""Austin City Hall (03000754), 90 South St., Austin.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1866 two-story American-bond brick city hall, NE-facing into slope, granite foundation, metal front-gable roof, two-bay front (entry + 6/2 window below, two tall 6/6 above), wall steps back above first story, small barred jail vents SE side, wooden flagpole at front gable, two-story metal-sided frame side addition ca1904 NW + upper rear shed addition. Photos 1-3 viewed.
MATCH: score 52.5 name-sim0.70 dist4.9m margin27.7; 8.8x11.9m main block, stage-5: footprint is main-block-only (8.8x11.9m=105.4m2); documented ca1904 side + rear additions cannot fit inside it without falsifying the brick block, so projections reduced (side 3.6->2.4m wide, rear 2.6->1.65m deep) and rear addition grounded (was floating from 3.4m), openings per Photo 3. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 8.8m at -45.7deg, v depth 11.9m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="03000754"; NAME="Austin City Hall"; GERS="98359306-57c5-49bd-90a0-9630c911022b"
ANG=-45.7; EAVE=6.8; TOTAL=9.0; W=8.8; D=11.9
WALL=[0.54, 0.31, 0.25, 1]; ROOF=[0.45, 0.44, 0.46, 1]; ACCENT=[0.85, 0.83, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-117.07171835,39.492515775)
FOOTPRINTS=[
 {'gersId': '98359306-57c5-49bd-90a0-9630c911022b', 'version': 1, 'outline': [[-117.0717318, 39.4924499], [-117.0716327, 39.492525], [-117.0717049, 39.4925817], [-117.071804, 39.4925065], [-117.0717318, 39.4924499]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000053c5f94097445dc090b52b9908bf4340bff451a195445dc030bb270f0bbf4340a11d26d096445dc0d60dcaea0cbf434035eecd6f98445dc0a148f7730abf434053c5f94097445dc090b52b9908bf4340",-117.07171835,39.492515775)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5 fix (largest first): additions reduced/grounded vs the
    # main-block-only footprint; Photo 3 addition openings added.
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.3)
    s.walls(-W2-2.4,-W2,-4.2,4.8,0,5.4,mat='accent')  # NW frame side addition (metal siding), reduced
    s.walls(-W2,W2,-D2-1.65,-D2,0,5.6,mat='accent')  # rear addition, grounded
    # Openings
    s.win(F,0.3,1.15,0.2,2.8,'door'); s.win(F,0.72,0.95,1.0,2.9)
    s.win(F,0.3,0.95,4.1,6.3); s.win(F,0.72,0.95,4.1,6.3)
    for t in (0.25,0.55,0.85): s.win(Rt,t,0.9,4.1,6.2)
    for t in (0.35,0.65): s.win(Rt,t,0.55,1.2,2.0)  # jail vents
    # Side addition per Photo 3: three small upper windows, lower door+window
    side=((-W2-2.4,-4.2),(-W2-2.4,4.8))
    for t in (0.28,0.52,0.76): s.win(side,t,0.75,3.7,4.9,mat='roof')  # dark glass on pale metal siding
    s.win(side,0.14,0.95,0.2,2.5,'door'); s.win(side,0.62,0.8,1.2,2.7,mat='roof')
    s.win(((-W2-2.4,4.8),(-W2,4.8)),0.5,0.85,3.7,4.9,mat='roof')
    # Rear addition per Photo 3: two horizontal upper windows, lower door
    rear=((W2,-D2-1.65),(-W2,-D2-1.65))
    for t in (0.3,0.7): s.win(rear,t,1.25,3.6,4.6,mat='roof')
    s.win(rear,0.5,0.95,0.2,2.5,'door')
    # Refinement
    s.column(0,D2+0.15,7.6,13.2,0.05,mat='trim')  # original wooden flagpole
    s.roof_shed_u(-W2-2.4,-W2,-4.2,4.8,4.9,5.9,over=0.22)
    s.roof_shed_v(-W2,W2,-D2-1.65,-D2,5.0,5.9,over=0.22)
    s.band(-W2,W2,-D2,D2,3.15,3.4,mat='trim',off=0.08)  # wall step-back line
    s.chimney(1.5,-D2+1.2,8.0,9.5,0.55)
    s.steps(F,0.3,w=1.8,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.8m/total 9.0m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
