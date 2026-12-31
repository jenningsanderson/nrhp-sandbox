#!/usr/bin/env python3
"""Ewing, Ruth, House (82004844), 712 2nd Ave., Yuma.
Evidence read/viewed: NPS nomination text (Section 7 / inventory form) + Photos PDF in tranche cache. One-story concrete-block house, rectangular plan about 28ft wide x 60ft deep, front given additional 12ft width by porch extension beyond north wall, main body and porch extension covered by hipped elements one smaller than other, gable ventilator at transition of hips on front roof plane, porch on four concrete-block columns, faceted block resembling rusticated stone. Photo: porch columns, gable vent, stone walls.
MATCH: assumptive nearest <=25m with matching road (2nd Ave); identity_held. South neighbour footprint is Riley House. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u width 13.0m at -89.1deg, v depth 21.7m, front facade at +v (front E). Modelled main mass u -4.2..8.0, v -8.0..9.4; openings are on modelled walls, not footprint bbox.
Stage-5 fix: Main body cut to documented 28 ft width (8.53 m); the extra 12 ft is now an open porch extension beyond the north wall under its own smaller hip on block columns, and the gable ventilator dormer enlarged at the hip transition.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="82004844"; NAME="Ewing, Ruth, House"; GERS="a3e26932-0827-4782-9439-faa51e9e4561"
ANG=-89.07; EAVE=3.3; TOTAL=5.3; W=12.97; D=21.70
WALL=[0.57, 0.49, 0.41, 1]; ROOF=[0.47, 0.43, 0.39, 1]; ACCENT=[0.85, 0.82, 0.74, 1]; TEXTURE="stone"
ANCHOR=(-114.62242042,32.71403423)
U0,U1,V0,V1=-4.18,8.01,-8.92,9.37  # modelled main mass (stage-5, documented dims)
FOOTPRINTS=[
 {'gersId': 'a3e26932-0827-4782-9439-faa51e9e4561', 'version': 4, 'outline': [[-114.6224359, 32.7140754], [-114.6225297, 32.7140741], [-114.6225274, 32.7139568], [-114.6222958, 32.71396], [-114.622298, 32.7140705], [-114.6224357, 32.7140686], [-114.6224359, 32.7140754]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000ce9662fdd5a75cc066f09cd2665b40407a92cf86d7a75cc0d735b5c7665b40404af7297dd7a75cc0df60b9ef625b40400b5cc3b1d3a75cc07a53910a635b40407097fdbad3a75cc0e94482a9665b404039d78bfcd5a75cc0dd0c9299665b4040ce9662fdd5a75cc066f09cd2665b4040",-114.62242042,32.71403423)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)

    s.walls(-0.52,U1,V0,V1,0,3.3)  # main body, documented 28 ft wide x 60 ft deep
    s.roof_hip(-0.52,U1,V0,V1,3.3,5.3,inset=3.9,over=0.32)
    s.win(((-0.52,V1),(U1,V1)),0.28,0.95,0.9,2.7,'rect')
    s.win(((-0.52,V1),(U1,V1)),0.78,0.95,0.9,2.7,'rect')
    s.win(((-0.52,V1),(U1,V1)),0.53,1.1,0.15,2.7,'door')
    for t in (0.3,0.65):
        s.win(((U1,V1),(U1,V0)),t,0.9,0.9,2.7,'rect')
        s.win(((U1,V0),(-0.52,V0)),t,0.9,0.9,2.7,'rect')
        s.win(((-0.52,V0),(-0.52,V1)),t,0.9,0.9,2.7,'rect')
    # 12 ft porch extension beyond north (-u) wall: open, smaller hip
    s.box(U0,-0.52,V1-7.5,V1+2.0,0,0.35,mat='trim')
    s.roof_hip(U0-0.2,-0.3,V1-7.5,V1+2.0,3.0,4.15,inset=1.5,over=0.25)
    s.roof_hip(-0.7,U1+0.2,V1,V1+2.0,3.0,4.0,inset=1.4,over=0.25)  # front porch hip
    for u,v in ((U0+0.35,V1+1.7),(U0+0.35,V1-3.5),(U0+0.35,V1-7.2),(2.0,V1+1.7),(5.2,V1+1.7),(U1-0.35,V1+1.7)):
        s.column(u,v,0.35,3.0,0.16)
    s.dormer(-0.5,V1-0.25,'N',3.6,w=2.0,h=1.4,depth=2.0)  # gable ventilator at hip transition
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.3m/total 5.3m from nomination form, story count and photo proportion; Overture height 4.707360744476318 noted not copied.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
