#!/usr/bin/env python3
"""Zion Baptist Church (02001497), Little Zion Church Rd. W, 2 mi. N of Lauderdale/Kemper County Line, Collinsville.
Evidence: Front-gabled weatherboard church, steeply pitched galvanized-tin roof, triangular-peaked louvered gable vent, tall triangular-peaked five-pane windows (four per side, paired at rear), simple SW facade entry. Photos 1-2 viewed.
MATCH: score 78.8, dist 4.5 m, area 129 m2, Overture name 'Zion Church' name-sim 0.73. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u along facade at 135deg, +v toward front (225deg from east). Blocks (ou,ov,W,D,eave,roof): [(0, 0, 9.9, 13, 4.2, 'gable_v')].
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='02001497'; NAME='Zion Baptist Church'; GERS='1f8f0e2c-9c3e-48ba-ac25-821cb47aa919'
ANG=135; EAVE=4.2; TOTAL=7.6; W=9.9; D=13
WALL=[0.92, 0.9, 0.84, 1]; ROOF=[0.62, 0.63, 0.65, 1]; ACCENT=[0.25, 0.27, 0.3, 1]; TEXTURE='clapboard'
ANCHOR=(-88.8816700,32.6090738)
FOOTPRINTS=[
 {'gersId': '1f8f0e2c-9c3e-48ba-ac25-821cb47aa919', 'version': 2, 'outline': [[-88.8815934, 32.6091093], [-88.8816898, 32.6091455], [-88.8817465, 32.6090382], [-88.8816501, 32.609002], [-88.8815934, 32.6091093]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000a557b9066c3856c04098254bf74d4040e00d0e9b6d3856c0b680d07af84d40403337df886e3856c0e281b7f6f44d4040f8808af46c3856c06b990cc7f34d4040a557b9066c3856c04098254bf74d4040',-88.8816700,32.6090738)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing (documented blocks inside footprint)
    s.walls(-4.95,4.95,-6.5,6.5,0,4.2)
    s.roof_gable(-4.95,4.95,-6.5,6.5,4.2,7.6,axis='v',over=0.35)
    # Stage 2: openings/features (bay rhythm from nomination/photos)
    F=((-4.95,6.5),(4.95,6.5)); Bk=((4.95,-6.5),(-4.95,-6.5))
    Lf=((-4.95,-6.5),(-4.95,6.5)); Rt=((4.95,6.5),(4.95,-6.5))
    for t in [0.167, 0.5, 0.833]:
        if abs(t-0.5)<0.01: s.win(F,t,1.5,0.15,2.6,"door")
        else: s.win(F,t,1.40,0.90,3.70,'gothic')
    for t in [0.125, 0.375, 0.625, 0.875]:
        s.win(Lf,t,0.95,0.90,3.70,'gothic'); s.win(Rt,t,0.95,0.90,3.70,'gothic')
        s.win(Bk,t,0.95,0.90,3.70,'gothic')
    # Stage 3: materials/refinement (porch, chimneys, documented details)
    s.win(((-4.95,6.5),(4.95,6.5)),0.5,0.85,4.9,6.8999999999999995,"disc")
    s.steps(((-4.95,6.5),(4.95,6.5)),0.5,w=2.6,top=0.7,n=4)
    s.box(-0.07,0.07,6.1,6.24,7.6,8.7,mat="trim")
    s.box(-0.45,0.45,6.1,6.24,8.25,8.42,mat="trim")
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave/total from nomination form, documented dimensions and photo proportion; Overture height not used.",photo_credit="NRHP nomination Photos PDF / Text PDF photos / MDAH substitute as noted in README")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
