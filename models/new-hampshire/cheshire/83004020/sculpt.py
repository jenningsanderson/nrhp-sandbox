#!/usr/bin/env python3
"""Eveleth Farm (83004020), Burpee Rd., Dublin.
Evidence read/viewed: NPS nomination Text (Section 7 inventory form) + Photos PDF, cache-cheshire-4. c.1822-23 1.5-story clapboard center-chimney Cape Cod farmhouse, 6/6 windows, doorway with sidelights in asymmetric 5-bay facade; 1981 west addition: 1-story wing + 1.5-story garage (gable facing south), gable roofs, clapboard, 6/6+9/6, transomed doorway, solar greenhouse along south wall of connecting wing, solar roof ventilators. Photo viewed (snow): main cape right, greenhouse centre, garage gable left.
MATCH: confident: score 35.8 with margin, 4.2m, 247.6m2 E-W outline converges with Cape + 1981 west wing/garage; Burpee candidate 194.8m rejected (that is 83004014). GERS f497e145-ca42-4c00-aa5f-d58ab34cd147 v4, score 35.8, dist 4.2m, area 247.6m2, Overture 2026-12-16.0. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 0deg from east. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83004020"; NAME="Eveleth Farm"; GERS="f497e145-ca42-4c00-aa5f-d58ab34cd147"
ANG=0; EAVE=3.4; TOTAL=6.6
WALL=[0.94, 0.93, 0.9, 1]; ROOF=[0.3, 0.29, 0.28, 1]; ACCENT=[0.52, 0.28, 0.2, 1]; TEXTURE="clapboard"
ANCHOR=(-72.07315816666667, 42.872240500000004)
FOOTPRINTS=[
 {'gersId': 'f497e145-ca42-4c00-aa5f-d58ab34cd147', 'version': 4, 'outline': [[-72.07334, 42.872255], [-72.073338, 42.872185], [-72.072987, 42.872189], [-72.072989, 42.872279], [-72.073148, 42.872277], [-72.073147, 42.872258], [-72.07334, 42.872255]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000007000000465f419ab10452c0e162450da66f454076e3dd91b10452c0e88711c2a36f45401f82aad1ab0452c029779fe3a36f4540f0fd0ddaab0452c069fe98d6a66f454024f1f274ae0452c0c806d2c5a66f45403c33c170ae0452c052d66f26a66f4540465f419ab10452c0e162450da66f4540",-72.07315816666667,42.872240500000004)
T,_th=uv_transform(ANG)

def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5: palette fixed - white clapboard walls, brick accent (chimney,
    # garage doors, sash); solar greenhouse/ventilator alone use dark glazing
    # (roof mat, 4-material palette limit). Wing/garage fenestration added.
    s.walls(0.8,14.0,-5.7,4.3,0,3.4)
    s.roof_gable(0.8,14.0,-5.7,4.3,3.4,6.6,axis="u",over=0.35)
    s.walls(-7.5,0.8,-6.1,1.9,0,2.9)
    s.roof_gable(-7.5,0.8,-6.1,1.9,2.9,4.9,axis="u",over=0.3)
    s.walls(-14.8,-7.5,-6.1,1.9,0,3.2)
    s.roof_gable(-14.8,-7.5,-6.1,1.9,3.2,6.0,axis="v",over=0.3)
    F=((0.8,-5.7),(14.0,-5.7))
    for t in (0.14,0.32,0.68,0.86): s.win(F,t,0.85,1.0,2.55)
    s.win(F,0.5,1.15,0.15,2.5,'door')
    for t in (0.3,0.65): s.win(((14.0,-5.7),(14.0,4.3)),t,0.85,1.0,2.55)
    for t in (0.25,0.55,0.85): s.win(((0.8,4.3),(14.0,4.3)),t,0.85,1.0,2.55)
    # wing fenestration (was sparse): south 6/6 pair, north pair, transom door
    WF=((-7.5,-6.1),(0.8,-6.1))
    for t in (0.18,0.45): s.win(WF,t,0.85,1.0,2.45)
    s.win(WF,0.82,1.0,0.15,2.45,'door')
    for t in (0.25,0.55,0.85): s.win(((-7.5,1.9),(0.8,1.9)),t,0.85,1.0,2.45)
    # garage: brick-toned doors, gable window, side windows
    for u in (-13.2,-9.2): s.box(u-1.15,u+1.15,-6.25,-6.05,0.1,2.3,mat='accent')
    s.win(((-14.8,-6.1),(-7.5,-6.1)),0.5,1.6,3.7,5.0)
    for t in (0.3,0.65):
        s.win(((-14.8,1.9),(-14.8,-6.1)),t,0.85,1.0,2.5)
        s.win(((-14.8,1.9),(-7.5,1.9)),t,0.85,1.0,2.5)
    s.chimney(7.4,-0.7,5.4,7.4,w=1.05,mat='accent')  # brick centre chimney
    s.box(-6.8,-1.2,-6.9,-6.0,0.2,2.5,mat='roof')  # solar greenhouse glazing
    s.box(-6.8,-1.2,-6.9,-5.6,2.5,3.15,mat='roof')
    for u in (-5.9,-4.6,-3.3,-2.0): s.box(u-0.06,u+0.06,-6.95,-6.88,0.2,2.5,mat='trim')
    s.box(-4.6,-3.2,-1.0,0.6,4.35,5.15,mat='roof')  # solar ventilator glazing
    s.band(0.8,14.0,-5.7,4.3,0,0.45,mat='roof',off=0.05)
    s.steps(F,0.5,w=1.8,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.4m/total 6.6m main Cape from form+photo; Overture height 7.39m broadly consistent, not used directly.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
