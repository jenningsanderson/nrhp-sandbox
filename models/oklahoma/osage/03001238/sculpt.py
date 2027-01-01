#!/usr/bin/env python3
"""Lincoln Colored School (03001238), 171 NE Walnut, Fairfax.
Evidence read/viewed: Section 7 + photo: 1929 single-story gable-front board-and-batten frame school facing south to Walnut St, sandstone foundation, paired entry doors centered in front gable under small gabled porch on 4x4 posts, four large 6/6 windows each east/west side, green asphalt shingle roof exposed rafter tails, brick chimney on ridge ~4/5 back, classroom 30x18ft + teacher quarters 10x18ft.
MATCH: score 90 point-in-footprint area 110.5m2 extents 13.2x8.4m, margin 79.1. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 13.2m at 90.0deg, v depth 8.4m, front facade at -v.
No procedural generator; explicit dimensions/features from evidence above."""
import sys
from pathlib import Path
REF="03001238"; NAME='Lincoln Colored School'; GERS="9d30a631-7224-4907-b18e-858b5f4ea02c"
ANG=90.0; EAVE=3.4; TOTAL=5.6; W=13.2; D=8.4
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.45, 0.45, 0.46, 1]; ACCENT=[0.2, 0.2, 0.22, 1]; TEXTURE="clapboard"
ANCHOR=(-96.70230640,36.57603360)
FOOTPRINTS=[
 {'gersId': '9d30a631-7224-4907-b18e-858b5f4ea02c', 'version': 4, 'outline': [[-96.702344, 36.575986], [-96.70225, 36.575986], [-96.70225, 36.576105], [-96.702344, 36.576105], [-96.702344, 36.575986]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ada23f34f32c58c0187ac4e8b94942406de7fba9f12c58c0187ac4e8b94942406de7fba9f12c58c0f20703cfbd494240ada23f34f32c58c0f20703cfbd494240ada23f34f32c58c0187ac4e8b9494240",-96.70230640,36.57603360)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.4)
    # Stage 2: openings/features (bay rhythm from evidence)
    F=((-W2,-D2),(W2,-D2)); Bk=((W2,D2),(-W2,D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
    for t in (0.2, 0.4, 0.6, 0.8): s.win(Lf,t,0.95,0.95,2.95,'rect'); s.win(Rt,t,0.95,0.95,2.95,'rect')
    s.win(F,0.5,1.7,0.2,3.0,'door')  # principal entry
    # Stage 3: materials/refinement
    s.band(-W2,W2,-D2,D2,EAVE-0.42,EAVE-0.12,mat='trim',off=0.08)  # cornice/eave band
    s.box(-W2-0.12,W2+0.12,-D2-0.12,D2+0.12,0,0.45,mat='trim')  # foundation plinth
    s.box(-1.6,1.6,-D2-1.4,-D2,0,0.25,mat='trim')  # porch deck
    for u in (-1.4,1.4): s.column(u,-D2-1.25,0.25,2.7,0.09)
    s.roof_gable(-1.7,1.7,-D2-1.5,-D2,2.7,3.6,axis='v',over=0.12)  # gabled entry porch
    s.win(F,0.5,1.8,0.25,2.6,'door'); s.chimney(0,D2-2.2,4.6,6.2,0.65)  # paired doors, ridge chimney
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 5.6m from nomination stories/dimensions + photo proportion; Overture height None noted, not used as total.",photo_credit="NRHP nomination Photos PDF / cited sources in docstring")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
