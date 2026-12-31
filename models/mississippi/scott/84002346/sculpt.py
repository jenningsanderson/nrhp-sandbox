#!/usr/bin/env python3
"""Lake Railroad Station (84002346), Brook St., Lake.
Evidence: One-story frame railroad station with story-and-a-half gable end, multi-paned gable windows, ornate milled brackets under gable and waiting-platform roof, bay window in station master's office, board-and-batten lower walls. Photo 1 viewed (north elevation).
MATCH: score 25.7, nearest footprint dist 14.3 m, area 161.8 m2, next scored candidate is a named church 205 m away; assumptive nearest flagged. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along facade at 0deg, +v toward front (90deg from east). Blocks (ou,ov,W,D,eave,roof): [(0, 0, 16, 10, 4.2, 'gable_u')].
No procedural generator; explicit dimensions from evidence above. Stage-5 fix round addressing the independent judge's largest discrepancy; still HELD pending re-judge."""
import math, sys
from pathlib import Path
REF='84002346'; NAME='Lake Railroad Station'; GERS='5f755a1c-db57-483e-a2cf-8751a750b510'
ANG=0; EAVE=4.2; TOTAL=7.6; W=16; D=10
WALL=[0.88, 0.82, 0.7, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.35, 0.3, 0.25, 1]; TEXTURE='board'
ANCHOR=(-89.3284819,32.3430213)
FOOTPRINTS=[
 {'gersId': '5f755a1c-db57-483e-a2cf-8751a750b510', 'version': 4, 'outline': [[-89.3283812, 32.343028], [-89.3285331, 32.3430948], [-89.3285826, 32.3430146], [-89.3284306, 32.3429477], [-89.3283812, 32.343028]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000c2a79432045556c05fce6c57e82b4040d309b2af065556c0beb6c887ea2b40403842507f075556c0778604e7e72b40405d80c701055556c085ded1b5e52b4040c2a79432045556c05fce6c57e82b4040',-89.3284819,32.3430213)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Massing (footprint-rooted documented blocks)
    s.walls(-8.0,8.0,-5.0,5.0,0,4.2)
    s.roof_gable(-8.0,8.0,-5.0,5.0,4.2,7.6,axis='u',over=0.35)
    # Openings/features (bay rhythm from nomination/photos)
    F=((-8.0,5.0),(8.0,5.0)); Bk=((8.0,-5.0),(-8.0,-5.0))
    Lf=((-8.0,-5.0),(-8.0,5.0)); Rt=((8.0,5.0),(8.0,-5.0))
    for t in [0.1,0.3,0.9]: s.win(F,t,1.1,0.9,3.6)
    s.win(F,0.5,1.4,0.15,2.6,"door")
    for t in [0.167, 0.5, 0.833]:
        s.win(Lf,t,0.95,0.90,3.70,'rect'); s.win(Rt,t,0.95,0.90,3.70,'rect')
        s.win(Bk,t,0.95,0.90,3.70,'rect')
    # Details (porch, chimneys, documented features)
    s.box(-8.0,8.0,5.0,7.0,0.25,0.5,mat="trim")  # porch deck
    s.roof_shed_v(-8.0,8.0,5.0,7.0,3.6,2.7,over=0.3)
    for i in range(6): s.column(-8.0+16*i/5,6.75,0.5,3.1,0.13)
    s.steps(((-8.0,7.0),(8.0,7.0)),0.5,w=2.4,top=0.5,n=3)
    # Stage-5: story-and-a-half cross-gabled end, bay window, milled brackets; invented round vent deleted
    s.walls(4.5,8.0,-5.5,5.5,0,5.0); s.roof_gable(4.5,8.0,-5.5,5.5,5.0,7.8,axis="v",over=0.3)
    for t in (0.25,0.5,0.75): s.win(((4.5,5.5),(8.0,5.5)),t,0.68,5.35,6.85)  # multi-paned gable window bank
    s.win(((4.5,5.5),(8.0,5.5)),0.5,1.1,0.9,3.6)
    s.brackets(((4.5,5.5),(8.0,5.5)),4.95,n=5)
    s.box(0.8,3.2,5.0,5.95,0.4,3.2,mat="wall"); s.roof_hip(0.8,3.2,5.0,5.95,3.2,3.75,inset=0.45,over=0.12)  # bay window
    s.win(((0.8,5.95),(3.2,5.95)),0.5,1.6,1.0,3.0)
    s.brackets(((-8.0,5.0),(8.0,5.0)),3.58,n=12)  # platform-roof brackets
    s.band(-8.0,8.0,-5.0,5.0,0,1.1,mat="accent",off=0.05)  # board-and-batten lower walls
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave/total from nomination form, documented dimensions and photo proportion; Overture height not used.",photo_credit="NRHP nomination Photos PDF / Text PDF photos / MDAH substitute as noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
