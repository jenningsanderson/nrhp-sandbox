#!/usr/bin/env python3
"""Locke, Elijah, House (79000206), 5 Grove Rd., Rye.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-rockingham-6).
Mid-18th-c. clapboard center-chimney house: two-story main block, one-story rear addition, stone foundation, panelled door in projecting gabled vestibule with sidelights/pilasters, 6/6 sash with molded casings, gable roof cropped eaves, center chimney on ridge, attached carriage barn east of rear addition. Exterior photo: dark weathered clapboard, five-bay front (south) and east side.
MATCH: Chosen c0f23819 score35.1 dist4.9m area231.6m2 with clear margin over 12fbc4ad (15.7, 24.3m north neighbour). Footprint subdivides into main block / rear addition / carriage barn as described.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 23deg from east.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="79000206"; NAME="Locke, Elijah, House"; GERS="c0f23819-53a6-47ba-9cdf-2101134f3278"
ANG=23; EAVE=5.6; TOTAL=8.8
WALL=[0.42, 0.3, 0.24, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.85, 0.82, 0.76, 1]; TEXTURE="clapboard"
ANCHOR=(-70.7716367,42.9923547)
FOOTPRINTS=[{'gersId': 'c0f23819-53a6-47ba-9cdf-2101134f3278', 'version': 4, 'outline': [[-70.7715714, 42.9924336], [-70.7716117, 42.9925012], [-70.7717582, 42.9924545], [-70.7716819, 42.9923266], [-70.7716943, 42.9923227], [-70.7716481, 42.9922452], [-70.7715985, 42.992261], [-70.7716129, 42.992285], [-70.771561, 42.9923016], [-70.7716289, 42.9924153], [-70.7715714, 42.9924336]]}]
UVPTS=[(8.3, 5.95), (8.2, 14.11), (-4.8, 14.02), (-4.6, -1.42), (-5.7, -1.42), (-5.58, -10.78), (-1.18, -10.75), (-1.23, -7.85), (3.38, -7.81), (3.2, 5.92)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000da61026d61b151c0ccb96f10087f4540802d0a1662b151c0d19e81470a7f4540de5a817c64b151c04f22c2bf087f454092da7a3c63b151c0b6f9da8e047f45409d407d7063b151c00aca236e047f45405061b6ae62b151c076ce05e4017f454021c9acde61b151c0520c9068027f4540fdaa121b62b151c0dba7e331037f45409f77634161b151c05de223bd037f454080892e5e62b151c067c6ec76077f4540da61026d61b151c0ccb96f10087f4540",-70.7716367,42.9923547)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5: five-bay front, projecting vestibule and steps moved
    # from the v=6.0 rear-junction wall to the outer v=14.1 facade;
    # sidelights added; carriage barn fenestrated, not a blank block.
    s.walls(-4.8,8.2,6.0,14.1,0,5.6)
    s.roof_gable(-4.8,8.2,6.0,14.1,5.6,8.8,axis='u',over=0.3)
    s.walls(-4.6,3.2,-1.4,6.0,0,3.2)
    s.roof_gable(-4.6,3.2,-1.4,6.0,3.2,5.0,axis='u',over=0.28)
    s.walls(-5.6,3.4,-10.8,-1.4,0,3.8)
    s.roof_gable(-5.6,3.4,-10.8,-1.4,3.8,6.4,axis='v',over=0.3)
    # projecting gabled vestibule on the true front (v=14.1)
    s.walls(0.85,2.55,14.1,15.25,0,3.1)
    s.roof_gable(0.85,2.55,14.0,15.35,3.1,4.15,axis='v',over=0.18)
    F=((-4.8,14.1),(8.2,14.1))
    for t in (0.1,0.27,0.73,0.9):
        s.win(F,t,0.95,1.15,3.15); s.win(F,t,0.95,3.75,5.35)
    s.win(F,0.5,0.95,3.75,5.35)
    s.win(((0.85,15.25),(2.55,15.25)),0.5,1.05,0.25,2.75,'door')
    for t in (0.14,0.86): s.win(((0.85,15.25),(2.55,15.25)),t,0.34,0.7,2.6)  # sidelights
    for t in (0.3,0.7):
        s.win(((8.2,6.0),(8.2,14.1)),t,0.95,1.15,3.15); s.win(((8.2,6.0),(8.2,14.1)),t,0.95,3.75,5.35)
        s.win(((-4.8,14.1),(-4.8,6.0)),t,0.95,1.15,3.15); s.win(((-4.8,14.1),(-4.8,6.0)),t,0.95,3.75,5.35)
    for t in (0.25,0.5,0.75): s.win(((3.2,-1.4),(3.2,6.0)),t,1.15,1.1,2.7)
    # carriage barn: doors, loft window, side windows, trim band
    s.win(((-5.6,-1.4),(-5.6,-10.8)),0.5,2.4,0.1,3.0,'door')
    s.win(((-5.6,-1.4),(-5.6,-10.8)),0.5,0.8,4.3,5.5)
    for t in (0.25,0.55,0.85):
        s.win(((3.4,-10.8),(3.4,-1.4)),t,0.85,1.2,2.9)
        s.win(((-5.6,-10.8),(3.4,-10.8)),t,0.85,1.2,2.9)
    s.band(-5.6,3.4,-10.8,-1.4,3.5,3.8,mat='trim',off=0.07)
    s.chimney(1.7,10.05,7.2,9.6,1.25,mat='accent')
    s.band(-4.8,8.2,6.0,14.1,0,0.65,mat='accent',off=0.07)
    s.box(0.62,0.85,15.09,15.25,0.25,3.0,mat='trim'); s.box(2.55,2.78,15.09,15.25,0.25,3.0,mat='trim')
    s.steps(((0.85,15.25),(2.55,15.25)),0.5,w=1.8,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.6m/total 8.8m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
