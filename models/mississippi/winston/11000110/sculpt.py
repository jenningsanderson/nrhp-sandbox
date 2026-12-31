#!/usr/bin/env python3
"""Baptist Church of Christ at Sardis (11000110), Sardis Rd, Louisville.
Evidence: 1917 small wood-frame vernacular one-room church, rectangular, high-pitched front-gable roof with gable returns, two symmetrically placed front doors, four 4/4 double-hung windows per side (78x38 in), clapboard walls. Section 7 + exterior photos in Text PDF viewed (Photos PDF not digitized separately).
MATCH: NPS point ~11 km NE; address 2185 Sardis Rd coords 33.0556,-88.8536 give 8.0x19.0 m rectangular footprint (area ~128 m2) matching front-gable church form, vs squarer 146 m2 neighbour. Fresh Overture fetch, flagged reassigned. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along facade at 180deg, +v toward front (270deg from east). Blocks (ou,ov,W,D,eave,roof): [(0, 0, 8, 17, 4.0, 'gable_v')].
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='11000110'; NAME='Baptist Church of Christ at Sardis'; GERS='881ae9a4-3f05-47d9-bfc4-1e260f87af09'
ANG=180; EAVE=4.0; TOTAL=7.8; W=8; D=17
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.62, 0.63, 0.65, 1]; ACCENT=[0.25, 0.27, 0.3, 1]; TEXTURE='clapboard'
ANCHOR=(-88.8535021,33.0555277)
FOOTPRINTS=[
 {'gersId': '881ae9a4-3f05-47d9-bfc4-1e260f87af09', 'version': 4, 'outline': [[-88.8535116, 33.0555459], [-88.8535368, 33.0555465], [-88.8535402, 33.0554341], [-88.8534598, 33.0554324], [-88.8534546, 33.0556032], [-88.8535099, 33.0556043], [-88.8535116, 33.0555459]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000070000006d301eef9f3656c0a4f6c7201c874040ae7bd058a03656c02174d0251c87404090341367a03656c0a64aef7618874040d85cda159f3656c0c491ac6818874040bbe70a009f3656c0c7c672011e874040fcd3fce79f3656c02c02ad0a1e8740406d301eef9f3656c0a4f6c7201c874040',-88.8535021,33.0555277)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (documented blocks inside footprint)
    s.walls(-4.0,4.0,-8.5,8.5,0,4.0)
    s.roof_gable(-4.0,4.0,-8.5,8.5,4.0,7.8,axis='v',over=0.35)
    # Stage 2: openings/features (bay rhythm from nomination/photos)
    F=((-4.0,8.5),(4.0,8.5)); Bk=((4.0,-8.5),(-4.0,-8.5))
    Lf=((-4.0,-8.5),(-4.0,8.5)); Rt=((4.0,8.5),(4.0,-8.5))
    for t in [0.25, 0.75]:
        if abs(t-0.5)<0.01: s.win(F,t,1.5,0.15,2.6,"door")
        else: s.win(F,t,1.40,0.90,3.50,'rect')
    for t in [0.125, 0.375, 0.625, 0.875]:
        s.win(Lf,t,0.95,0.90,3.50,'rect'); s.win(Rt,t,0.95,0.90,3.50,'rect')
        s.win(Bk,t,0.95,0.90,3.50,'rect')
    s.win(F,0.5,1.6,0.15,2.7,"door")
    # Stage 3: materials/refinement (porch, chimneys, documented details)
    s.steps(((-4.0,8.5),(4.0,8.5)),0.5,w=2.6,top=0.7,n=4)
    s.win(((-4.0,8.5),(4.0,8.5)),0.5,0.85,4.7,7.1,"disc")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave/total from nomination form, documented dimensions and photo proportion; Overture height not used.",photo_credit="NRHP nomination Photos PDF / Text PDF photos / MDAH substitute as noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
