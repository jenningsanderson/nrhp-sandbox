#!/usr/bin/env python3
"""Oliver House (85003439), 1 mi. SW of Moscow off MS 493, Moscow.
Evidence: One-story clapboard dog-trot house on brick piers, broken-slope gabled roof overhanging gable ends, NW facade recessed central porch/loggia flanked by single-bay cabinet rooms, molded box columns with scroll brackets, open central dog-trot passage, original gabled rear wing; outside-end brick chimneys missing at nomination. Photo 1 viewed.
MATCH: score 18.4, nearest footprint dist 21.6 m, area 201.8 m2, only other candidate 109 m; assumptive nearest (<=25 m) flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along facade at 225deg, +v toward front (315deg from east). Blocks (ou,ov,W,D,eave,roof): [(0, 0, 16, 12, 3.8, 'gable_u')].
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent judge's largest discrepancy; still HELD pending re-judge."""
import math, sys
from pathlib import Path
REF='85003439'; NAME='Oliver House'; GERS='52bdb34c-1033-4034-8d23-57eb5a9a7f40'
ANG=225; EAVE=3.8; TOTAL=6.4; W=16; D=12
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.25, 0.27, 0.3, 1]; TEXTURE='clapboard'
ANCHOR=(-88.8147363,32.7016851)
FOOTPRINTS=[
 {'gersId': '52bdb34c-1033-4034-8d23-57eb5a9a7f40', 'version': 4, 'outline': [[-88.81466, 32.7016359], [-88.8146837, 32.701779], [-88.8148378, 32.701761], [-88.8148188, 32.7016458], [-88.8147109, 32.7016585], [-88.8147063, 32.7016305], [-88.81466, 32.7016359]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000070000000057b263233456c08a198634cf59404065051ac7233456c08202efe4d3594040dba2714d263456c0db4df04dd35940409f8ac0fd253456c019309287cf59404076cc2f39243456c0ef3a1bf2cf5940401796e425243456c025b03907cf5940400057b263233456c08a198634cf594040',-88.8147363,32.7016851)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage-5: recessed central loggia/dog-trot passage open through, flanked by
    # single-bay cabinet rooms; broken-slope roof; gabled rear wing. Missing
    # outside-end chimneys correctly not invented.
    s.walls(-8.0,-2.2,-6.0,6.0,0,3.8); s.walls(2.2,8.0,-6.0,6.0,0,3.8)
    s.roof_gable(-8.0,8.0,-3.6,3.6,4.35,6.4,axis='u',over=0.35)  # upper slope
    s.roof_shed_v(-8.0,8.0,3.6,7.3,4.38,3.5,over=0.25)  # broken-slope front eave over loggia
    s.roof_shed_v(-8.0,8.0,-7.3,-3.6,3.5,4.38,over=0.25)  # broken-slope rear eave
    s.box(-2.2,2.2,-6.0,7.1,0.18,0.4,mat="trim")  # open passage floor, through the house
    for u in (-5.1,5.1):  # single-bay cabinet rooms
        s.win(((-8.0,6.0),(8.0,6.0)),(u+8)/16,1.05,1.0,3.1)
        s.win(((8.0,-6.0),(-8.0,-6.0)),(8-u)/16,1.05,1.0,3.1)
    s.win(((-8.0,-6.0),(-8.0,6.0)),0.5,0.95,1.0,3.1); s.win(((8.0,6.0),(8.0,-6.0)),0.5,0.95,1.0,3.1)
    s.win(((-2.2,6.0),(-2.2,-6.0)),0.38,1.1,0.4,2.7,"door")  # doors off the passage
    s.win(((2.2,-6.0),(2.2,6.0)),0.38,1.1,0.4,2.7,"door")
    for u in (-2.45,2.45):  # molded box columns with scroll brackets
        s.box(u-0.19,u+0.19,6.55,6.93,0.4,3.5,mat="trim")
        s.box(u-0.34,u+0.34,6.5,6.98,3.12,3.5,mat="trim")
    s.walls(-7.0,-2.2,-11.0,-6.0,0,3.4)  # original gabled rear wing
    s.roof_gable(-7.0,-2.2,-11.0,-6.0,3.4,5.4,axis='v',over=0.3)
    s.win(((-2.2,-11.0),(-7.0,-11.0)),0.5,0.95,1.0,2.9)
    s.win(((-7.0,-11.0),(-7.0,-6.0)),0.5,0.95,1.0,2.9); s.win(((-2.2,-6.0),(-2.2,-11.0)),0.5,0.95,1.0,2.9)
    for u,v in ((-7.6,5.6),(7.6,5.6),(-7.6,-5.6),(7.6,-5.6)):  # brick piers
        s.box(u-0.35,u+0.35,v-0.35,v+0.35,0,0.42,mat="accent")
    s.steps(((-2.2,7.1),(2.2,7.1)),0.5,w=2.0,top=0.4,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave/total from nomination form, documented dimensions and photo proportion; Overture height not used.",photo_credit="NRHP nomination Photos PDF / Text PDF photos / MDAH substitute as noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
