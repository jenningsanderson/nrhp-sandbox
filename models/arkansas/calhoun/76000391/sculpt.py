#!/usr/bin/env python3
"""Dunn House (76000391), W of Hampton on AR 4, Hampton.
Evidence: 1909 one-and-one-half-story L-shaped clapboard Dunn House, medium gable roofs each section, boxed cornice/plain frieze, three chimney stacks, large central front gable dormer imbricated siding/eyebrow window, enclosed east balcony over porch hipped roof brackets/gingerbread, eighteen Doric porch columns curving around SE corner across south/east/part north, double-hung windows, entries with transoms/sidelights, brick-stilt foundation. Section 7 read, photos viewed (Photos PDF placeholder).
MATCH: score 90.0 point-in-footprint, dist 0.0m, area 180.7m2, only candidate; 18.4x12.2m skewed rectangle includes wraparound porch. Identity confident.
Frame: u at -4deg from east, v=u+90. Anchor=footprint ring vertex-mean, never NRHP point.
No procedural generator; explicit dimensions from evidence."""
import math, sys
from pathlib import Path
REF="76000391"; NAME="Dunn House"; GERS="f186d271-cc3e-4642-a547-655708da3c58"
ANG=-4; EAVE=3.6; TOTAL=7.4
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.45, 0.4, 0.34, 1]; TEXTURE="clapboard"
ANCHOR=(-92.519505225, 33.53609245)
FOOTPRINTS=[{'gersId': 'f186d271-cc3e-4642-a547-655708da3c58', 'version': 4, 'outline': [[-92.5194095, 33.5360483], [-92.5194134, 33.5361421], [-92.519601, 33.5361366], [-92.519597, 33.5360428], [-92.5194095, 33.5360483]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000d4ee57013e2157c0c7c90e3b9dc44040ab86b3113e2157c01fc1e84da0c44040027e8d24412157c02598c51fa0c440406286c613412157c0cda0eb0c9dc44040d4ee57013e2157c0c7c90e3b9dc44040",-92.519505225,33.53609245)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 1: footprint lock + massing
    s.walls(-9,5,-3,6,0,3.6); s.roof_gable(-9,5,-3,6,3.6,7.0,axis='u',over=0.5)
    s.walls(0,7,-3,6,0,3.6); s.roof_gable(0,7,-3,6,3.6,7.4,axis='v',over=0.5)
    s.box(-9.2,9.2,-6.2,-3,0.25,0.45,mat='trim'); s.box(7,9.2,-6.2,6,0.25,0.45,mat='trim')
    s.roof_shed_v(-9.2,9.2,-6.4,-2.8,3.0,3.7); s.roof_shed_u(6.8,9.4,-6.2,6,3.7,3.0)
    # Stage 2: openings/features
    F=((-9,-3),(5,-3)); s.win(F,0.5,1.4,0.45,2.9,'door')
    for t in (0.15,0.32,0.68,0.86): s.win(F,t,1.0,1.1,2.8)
    for t in (0.25,0.55,0.85): s.win(((7,-3),(7,6)),t,1.0,1.1,2.8)
    for t in (0.2,0.5,0.8): s.win(((-9,6),(5,6)),t,1.0,1.1,2.8)
    s.walls(5.2,8.6,-1.5,2.5,3.35,5.4); s.roof_hip(5.2,8.6,-1.5,2.5,5.4,6.4,1.4,over=0.35)
    s.win(((8.6,-1.5),(8.6,2.5)),0.5,1.2,3.8,5.1,'door')
    # Stage 3: materials/refinement
    for i in range(9): s.column(-8.6+i*2.2,-5.9,0.45,3.05,0.11)
    for i in range(6): s.column(8.9,-4.5+i*2.0,0.45,3.05,0.11)
    s.dormer(-2,-2.6,'S',4.1,w=3.0,h=1.9,depth=2.4)
    s.chimney(-6,1.5,6.0,7.8,0.65); s.chimney(1,1.5,6.2,8.0,0.65); s.chimney(3.5,4.5,6.4,8.1,0.65)
    s.steps(((-9,-6.2),(5,-6.2)),0.57,w=2.2,top=0.45,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 3.6m/total 7.4m from nomination form, photo proportion and footprint scale; Overture height 4.3830437660217285 not directly used.",photo_credit="NRHP nomination Text PDF photo pages")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
