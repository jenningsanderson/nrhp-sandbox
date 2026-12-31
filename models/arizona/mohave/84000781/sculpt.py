#!/usr/bin/env python3
"""Horse Valley Ranch (84000781), Lake Mead National Recreation Area, Littlefield.
Evidence: Ranch house: rectangular log cabin 21x29ft, stone fireplace/chimney, concrete hearth, long wall single door + two pairs of six-lite windows, rear similar windows no door, end wall single door + pair six-lite sash, log walls ~1ft dia chinked concrete, gable end over door wood shakes, corrugated/mineral roof. Barn-shed/privy/corral are other complex elements. Photos 1+3 viewed.
MATCH: Polygon-overlap candidate 57.8m2 (8.7x6.7m) = 21x29ft=56.6m2 ranch house exactly; 31.6m2 candidate = 14x26ft barn-shed, rejected for main house. Complex flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 8.7m at -2.2deg, v depth 6.7m, front facade at +v unless noted in stage-3 comments.
No procedural generator; explicit dimensions/features from evidence above."""
import math, sys
from pathlib import Path
REF="84000781"; NAME="Horse Valley Ranch"; GERS="2613fe8b-3999-47b6-9571-b102033a6385"
ANG=-2.2; EAVE=2.9; TOTAL=4.4; W=8.7; D=6.7
WALL=[0.42, 0.34, 0.26, 1]; ROOF=[0.5, 0.48, 0.46, 1]; ACCENT=[0.25, 0.2, 0.16, 1]; TEXTURE="clapboard"
ANCHOR=(-113.50190400,36.11809625)
FOOTPRINTS=[
 {'gersId': '2613fe8b-3999-47b6-9571-b102033a6385', 'version': 4, 'outline': [[-113.501953, 36.118067], [-113.501857, 36.118065], [-113.501855, 36.118125], [-113.501951, 36.118128], [-113.501953, 36.118067]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000043c879ff1f605cc051dec7d11c0f42403291d26c1e605cc0b0e600c11c0f424062156f641e605cc085eb51b81e0f4240734c16f71f605cc0f65e7cd11e0f424043c879ff1f605cc051dec7d11c0f4240",-113.50190400,36.11809625)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=0.4)
    # Stage 2: openings/features (on modelled walls)
    s.win(F,0.3,1.15,1.15,2.35,'rect')
    s.win(F,0.7,1.15,1.15,2.35,'rect')
    s.win(F,0.5,1.15,0.25,2.45,'door')
    s.win(Lf,0.5,1.15,1.15,2.35,'rect')
    s.win(Rt,0.5,1.15,1.15,2.35,'rect')
    s.win(Bk,0.33,1.15,1.15,2.35,'rect')
    s.win(Bk,0.67,1.15,1.15,2.35,'rect')
    # Stage 3: materials/refinement + documented features
    for v in (-1.6,-0.9,0.9,1.6): s.band(-W2,W2,v-0.09,v+0.09,0.5,2.7,mat='accent',off=0.03)  # log-course suggestion sides
    s.win(Rt,0.5,1.1,0.2,2.3,'door'); s.win(Rt,0.22,0.9,1.15,2.35)
    s.steps(F,0.5,w=1.6,top=0.25,n=1)
    # Stage 5 fix: log construction reads; chimney to scale
    for i in range(8):
        h=0.28+i*0.33; s.band(-W2,W2,-D2,D2,h,h+0.2,mat='accent',off=0.07)  # log courses, all walls
        s.band(-W2,W2,-D2,D2,h+0.2,h+0.3,mat='trim',off=0.045)  # concrete chinking
    s.chimney(W2-0.55,0,3.2,4.95,0.55)  # stone chimney, reduced (supersedes stage-3 bulk visually at eave)
    for t in (0.32,0.44,0.62,0.74): s.win(F,t,0.62,1.2,2.35)  # paired six-lite, long wall
    for t in (0.32,0.44,0.62,0.74): s.win(Bk,t,0.62,1.2,2.35)  # rear pairs, no door
    s.win(Rt,0.68,0.9,1.2,2.35)
    for h in (3.15,3.55,3.95): s.band(W2-0.15,W2+0.15,-2.2,2.2,h,h+0.12,mat='accent',off=0.05)  # shake gable end
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 2.9m/total 4.4m from nomination form stories + photo proportion; Overture height None not relied on.",photo_credit="NRHP nomination Photos PDF / inventory form")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
