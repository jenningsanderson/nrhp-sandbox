#!/usr/bin/env python3
"""Boscawen Public Library (81000073), King St., Boscawen.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos). 1912-13 one-storey brick Colonial Revival library by Guy Lowell, east side of King St facing west: semicircular pillared portico (two Doric + two half-engaged columns, half-circular granite steps), divided door with semicircular fanlight + half sidelights, mutuled cornices, two full-length 20/20 windows recessed under blind arches with marble keystone/imposts and iron grills, two end chimneys (south false), slate gable roof, ell with smaller rooms behind, bullseye window high on south chimney wall, dignified rear door. Photo 1 (west front) viewed.
MATCH: confident: score 37.9, dist 2.1m, area 202m2, 14.9x14.4m; next candidates 27.9m+ rejected by distance/size. Rectangle outline incl rear ell; main reading room at front (+v, SW), ell behind. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 135deg from east, v = u+90deg. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="81000073"; NAME="Boscawen Public Library"; GERS="d8046a4f-77f4-4361-af87-e114437f52b4"
ANG=135; EAVE=4.7; TOTAL=7.4
WALL=[0.6, 0.36, 0.31, 1]; ROOF=[0.38, 0.4, 0.42, 1]; ACCENT=[0.45, 0.33, 0.29, 1]; TEXTURE="brick"
ANCHOR=(-71.62504025, 43.31931525)
FOOTPRINTS=[
 {'gersId': 'd8046a4f-77f4-4361-af87-e114437f52b4', 'version': 2, 'outline': [[-71.625039, 43.319406], [-71.625165, 43.31932], [-71.625041, 43.319224], [-71.624916, 43.319311], [-71.625039, 43.319406]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000050000005fee93a300e851c0b612ba4be2a84540a5660fb402e851c0b77a4e7adfa845402f6af7ab00e851c0950c0055dca84540d1afad9ffee751c06420cf2edfa845405fee93a300e851c0b612ba4be2a84540",-71.62504025,43.31931525)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
# stage1 massing
    s.walls(-7.4,7.4,-1.5,7.0,0,4.7)  # main library block, front +v (west)
    s.roof_gable(-7.4,7.4,-1.5,7.0,4.7,7.4,axis='u',over=0.4)
    s.walls(-5.2,5.2,-7.1,-1.5,0,4.0)  # rear ell, smaller rooms
    s.roof_gable(-5.2,5.2,-7.1,-1.5,4.0,6.2,axis='u',over=0.35)
    # stage2 openings
    F=((-7.4,7.0),(7.4,7.0))
    s.win(F,0.5,1.7,0.45,3.55,'door')
    for u in (-4.7,4.7): s.win(F,(u+7.4)/14.8,1.45,0.75,3.95)
    for v in (1.2,4.4):
        s.win(((7.4,7.0),(7.4,-1.5)),(7.0-v)/8.5,0.95,1.15,3.5)
        s.win(((-7.4,-1.5),(-7.4,7.0)),(v+1.5)/8.5,0.95,1.15,3.5)
    s.win(((7.4,7.0),(7.4,-1.5)),0.12,0.85,4.9,5.75,'disc')  # south bullseye (end wall)
    for u in (-3.2,3.2): s.win(((5.2,-7.1),(-5.2,-7.1)),(5.2-u)/10.4,0.95,1.15,3.3)
    s.win(((5.2,-7.1),(-5.2,-7.1)),0.5,1.15,0.35,2.9,'door')  # rear door
    # stage3 refinement
    for u in (-4.7,4.7):  # blind arches over tall windows
        s.box(u-1.05,u-0.88,7.0,7.14,0.6,4.35,mat='accent'); s.box(u+0.88,u+1.05,7.0,7.14,0.6,4.35,mat='accent')
        s.box(u-1.05,u+1.05,7.0,7.14,4.12,4.42,mat='trim')
    s.cyl(0,7.0,2.05,4.05,4.55,mat='trim',seg=16)  # semicircular portico entablature read
    for u in (-1.55,1.55): s.column(u,8.15,0.45,4.05,0.19)
    for u in (-0.85,0.85): s.column(u,8.75,0.45,4.05,0.19)
    s.band(-7.4,7.4,-1.5,7.0,4.35,4.7,mat='trim',off=0.12)  # mutuled cornice
    s.band(-7.4,7.4,-1.5,7.0,0,0.6,mat='accent',off=0.07)
    s.chimney(-6.7,2.75,5.6,8.15,w=1.25,mat='accent'); s.chimney(6.7,2.75,5.6,8.15,w=1.25,mat='accent')  # end chimneys, south false
    s.steps(F,0.5,w=3.4,top=0.45,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.7m/total 7.4m: one tall storey + slate gable from Photo 1; Overture height 4.13m corroborates eave scale.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
