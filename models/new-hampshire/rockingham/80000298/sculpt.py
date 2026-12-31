#!/usr/bin/env python3
"""Dame School (80000298), NH 152, Nottingham.
Evidence read/viewed: NPS nomination Section 7 text + Photos PDF (cache-rockingham-6).
1.5-story clapboard Greek Revival former meeting house/school 28ft6in x 40ft9in, gable roof and steeple, single entrance with transom flanked by two windows centered in narrow end, raking cornices with small eave returns, seven 6/6 windows each side (three per side blocked in 1980), miniature-pediment window casings, echinus-profile cornices, three-stage steeple: box lower stage, flush-boarded belfry with segmental-arched louvered openings and moulded cornice, short spire from shallow hipped belfry roof with quill-pen weathervane, concrete foundation, concrete-block chimney NE corner, modern wing SE to school.
MATCH: Chosen 4abf1c03 score90 point-in-footprint area125.5m2; 12.5m length = 40ft9in documented, width inflated by modern SE wing so main block modelled at documented 8.7m width inside footprint. Rejected cc09eae7 (36.2m, similar-size neighbour east).
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 0deg from east.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="80000298"; NAME="Dame School"; GERS="4abf1c03-ff3d-48e7-a3d9-9d87bb030ac8"
ANG=0; EAVE=4.2; TOTAL=12.5
WALL=[0.95, 0.94, 0.9, 1]; ROOF=[0.3, 0.3, 0.32, 1]; ACCENT=[0.55, 0.52, 0.48, 1]; TEXTURE="clapboard"
ANCHOR=(-71.1024539,43.1208296)
FOOTPRINTS=[{'gersId': '4abf1c03-ff3d-48e7-a3d9-9d87bb030ac8', 'version': 4, 'outline': [[-71.1023772, 43.1208751], [-71.1025273, 43.1208779], [-71.1025306, 43.120784], [-71.1023805, 43.1207812], [-71.1023772, 43.1208751]]}]
UVPTS=[(6.23, 5.04), (-5.96, 5.34), (-6.23, -5.04), (5.96, -5.34)]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ca7619598dc651c04bb3d4d5788f45409f1caace8fc651c093a751ed788f4540b67581dc8fc651c0a6f0a0d9758f4540e1cff0668dc651c05ffc23c2758f4540ca7619598dc651c04bb3d4d5788f4540",-71.1024539,43.1208296)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 3: materials/refinement (bands, chimneys, porches, steps).
    s.walls(-6.2,6.2,-4.35,4.35,0,4.2)  # documented 40ft9 x 28ft6, front west narrow end
    s.roof_gable(-6.2,6.2,-4.35,4.35,4.2,7.2,axis='u',over=0.35)
    s.walls(-4.9,-2.7,-1.1,1.1,6.2,8.3)  # steeple box stage
    s.walls(-4.75,-2.85,-0.95,0.95,8.3,10.1)  # belfry
    s.pyramid(-3.8,0,1.25,1.25,10.1,10.75)  # shallow hipped belfry roof
    s.pyramid(-3.8,0,0.62,0.62,10.55,12.5)  # short spire
    for t in (0.09,0.23,0.37,0.5,0.63,0.77,0.91):
        s.win(((-6.2,-4.35),(6.2,-4.35)),t,0.9,1.25,3.55)
        s.win(((6.2,4.35),(-6.2,4.35)),t,0.9,1.25,3.55)
    F=((-6.2,4.35),(-6.2,-4.35))
    s.win(F,0.5,1.1,0.3,2.9,'door')
    for t in (0.2,0.8): s.win(F,t,0.9,1.25,3.55)
    s.win(F,0.5,0.85,4.7,6.1)  # gable window
    for seg in (((-4.75,0.95),(-4.75,-0.95)),((-2.85,0.95),(-4.75,0.95)),((-2.85,-0.95),(-2.85,0.95)),((-4.75,-0.95),(-2.85,-0.95))):
        s.win(seg,0.5,0.85,8.65,9.85,'arch')
    s.band(-6.2,6.2,-4.35,4.35,3.85,4.2,mat='trim',off=0.13)  # echinus cornice
    s.band(-6.2,6.2,-4.35,4.35,0,0.55,mat='accent',off=0.06)  # concrete foundation
    s.chimney(5.55,3.75,3.4,6.4,0.65,mat='accent')  # NE concrete-block chimney
    s.cyl(-3.8,0,0.035,12.5,13.25,mat='accent',seg=6)  # quill weathervane rod
    s.box(-4.25,-3.35,-0.04,0.04,12.95,13.2,mat='accent')  # quill vane
    s.steps(F,0.5,w=1.9,top=0.35,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.2m/total 12.5m from nomination form, documented dimensions and photo proportion.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
