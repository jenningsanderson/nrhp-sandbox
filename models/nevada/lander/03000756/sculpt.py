#!/usr/bin/env python3
"""Austin Masonic and Odd Fellows Hall (03000756), 105 Main St., Austin.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF. 1867-68 SW-facing two-story brick hall, asphalt-roll front-gable roof ventilators, tall front parapet corbelled dentils recessed signage panels cast-iron vents shaped end corners, five segmental-arched second-story openings (center false window), shed awning corrugated metal on poles over five recessed entry bays brick piers jack arches double-leaf doors, rear stepped parapet shed wing, detached rear outbuilding via deck NOT modelled. Photos 1-2 viewed.
MATCH: score 38.2 dist1.8m margin4.8; rejected 799.7m2 merged neighbour (score33.4) as oversize multi-building footprint, 288m2 11.3x25.4m fits hall+rear wing. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 11.3m at 126.2deg, v depth 25.4m, front facade at +v.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="03000756"; NAME="Austin Masonic and Odd Fellows Hall"; GERS="ad94248a-0541-4178-bad6-1f997c4aa1df"
ANG=126.2; EAVE=7.6; TOTAL=8.8; W=11.3; D=25.4
WALL=[0.56, 0.33, 0.27, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.85, 0.83, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-117.0706336,39.49264506)
FOOTPRINTS=[
 {'gersId': 'ad94248a-0541-4178-bad6-1f997c4aa1df', 'version': 1, 'outline': [[-117.0708018, 39.4926001], [-117.0707238, 39.4925182], [-117.0704848, 39.4926537], [-117.0705628, 39.4927355], [-117.0705948, 39.4927178], [-117.0708018, 39.4926001]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000006000000dedf450488445dc0cfc023850dbf434020031ebd86445dc0a7d71cd60abf43405eb7add282445dc06fe0c4460fbf43401c94d51984445dc0030af5f411bf434021510da084445dc01b947a6011bf4340dedf450488445dc0cfc023850dbf4340",-117.0706336,39.49264506)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='v',over=0.25)
    s.walls(-W2,W2,D2-0.45,D2,7.6,9.3)  # tall front parapet
    # Stage 2: openings/features
    for t in (0.12,0.31,0.69,0.88): s.win(F,t,1.0,4.6,7.0,'arch')
    s.win(F,0.5,1.0,4.6,7.0,'arch',mat='wall')  # center false window
    for t in (0.12,0.31,0.5,0.69,0.88): s.win(F,t,1.65,0.15,3.3,'door')
    s.win(Bk,0.3,0.95,4.6,6.8); s.win(Bk,0.65,1.05,4.2,6.6,'door')
    # Stage 3: materials/refinement
    s.roof_shed_v(-W2-0.2,W2+0.2,D2,D2+2.4,4.15,3.55,over=0.15)  # storefront awning
    for u in (-5,-2.5,0,2.5,5): s.column(u,D2+2.25,0,3.6,0.07,mat='accent')
    s.band(-W2,W2,D2-0.45,D2,8.85,9.3,mat='trim',off=0.09)
    s.box(-3.6,-1.2,D2,D2+0.09,7.95,8.55,mat='accent'); s.box(1.2,3.6,D2,D2+0.09,7.95,8.55,mat='accent')  # signage panels
    s.chimney(2.5,-4,8.2,9.4,0.55); s.chimney(-2.5,3,8.2,9.4,0.55)  # roof ventilators/flues
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 8.8m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
