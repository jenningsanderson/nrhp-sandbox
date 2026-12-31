#!/usr/bin/env python3
"""Asbury United Methodist Church (83004009), NH 63, Chesterfield.
Evidence read/viewed: NPS nomination Text Section 7/inventory description + Photos PDF. Section 7 + Photo 1 viewed: wood-frame Greek Revival church, NW gable facade as tetrastyle Doric portico (four pilasters, entablature, closed pediment with two square windows), two outer doorways with gallery 8/8 windows above and central window, full-width porch with lattice below/balustrade/central steps, slate gable roof, two-stage tower at front of ridge (clapboard lower stage, flat-roofed belfry lattice openings, weathervane; original third-stage drum/dome removed 1962), three large 20/20 side windows each side, blank shingled rear, one brick stove chimney near rear north slope.
MATCH: Chosen 6d84f992 v2 score36.8 dist3.2 area299.7: 20.7x14.7m rectangle, long axis ESE from NW facade, vs nomination ~58ft deep plus porch. REJECTED 11a68be4/74582b02 smaller northern buildings by size/distance. Confident. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at -9.0deg, explicit extents in build().
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='83004009'; NAME='Asbury United Methodist Church'; GERS='6d84f992-26bf-4df7-a30b-28dabf5caa36'
ANG=-9.0; EAVE=7.0; TOTAL=15.6
WALL=[0.93, 0.91, 0.86, 1]; ROOF=[0.32, 0.34, 0.37, 1]; ACCENT=[0.15, 0.18, 0.22, 1]; TEXTURE='clapboard'
ANCHOR=(-72.4701325, 42.8882)
FOOTPRINTS=[
 {'gersId': '6d84f992-26bf-4df7-a30b-28dabf5caa36', 'version': 2, 'outline': [[-72.470021, 42.88812], [-72.469993, 42.888251], [-72.470244, 42.88828], [-72.470272, 42.888149], [-72.470021, 42.88812]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000badbf5d2141e52c0367689eaad7145405516855d141e52c0d4d17135b2714540f9484a7a181e52c06fd8b628b37145405e0ebbef181e52c0d07cceddae714540badbf5d2141e52c0367689eaad714540',-72.4701325,42.8882)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    # u ESE depth, facade west -u; main u[-8.2,10.4], porch u[-10.4,-8.2], width v[-7.35,7.35]
    s.walls(-8.2,10.4,-7.35,7.35,0,7.0)
    s.roof_gable(-8.2,10.4,-7.35,7.35,7.0,11.0,axis="u",over=0.35)  # slate gable
    s.box(-10.4,-8.2,-7.35,7.35,0,0.85,mat='trim')  # porch deck, lattice enclosure below
    s.walls(-8.2,-4.6,-1.9,1.9,7.0,12.6)  # tower lower stage
    s.box(-8.45,-4.35,-2.15,2.15,12.6,12.95,mat='trim')
    for u,v in ((-7.9,-1.6),(-4.9,-1.6),(-7.9,1.6),(-4.9,1.6)): s.column(u,v,12.95,14.9,0.2)
    s.box(-7.65,-5.15,-1.35,1.35,12.95,14.9,mat='accent')  # belfry lattice core
    s.box(-8.5,-4.3,-2.2,2.2,14.9,15.35,mat='trim')  # flat belfry roof/entablature
    s.cyl(-6.4,0,0.05,15.35,16.1,mat='accent',seg=6)  # weathervane stem
    # === STAGE2 ===
    for v in (-4.2,4.2):
        s.win(((-8.2,-7.35),(-8.2,7.35)),(v+7.35)/14.7,1.2,0.85,3.35,'door')
        s.win(((-8.2,-7.35),(-8.2,7.35)),(v+7.35)/14.7,1.1,4.1,6.1,'rect')  # gallery 8/8
    s.win(((-8.2,-7.35),(-8.2,7.35)),0.5,1.1,2.2,4.6,'rect')  # central facade window
    for v in (-2.6,2.6):
        s.win(((-8.2,-7.35),(-8.2,7.35)),(v+7.35)/14.7,1.15,7.9,9.3,'rect')  # pediment square windows
    for u in (-3.5,1.5,6.5):  # three large 20/20 side windows
        s.win(((-8.2,7.35),(10.4,7.35)),(u+8.2)/18.6,1.35,2.1,6.0,'rect')
        s.win(((10.4,-7.35),(-8.2,-7.35)),(u+8.2)/18.6,1.35,2.1,6.0,'rect')
    # === STAGE3 ===
    for v in (-6.6,-2.2,2.2,6.6): s.box(-8.42,-8.18,v-0.28,v+0.28,0.85,6.55,mat='trim')  # Doric pilasters
    s.band(-8.2,10.4,-7.35,7.35,6.55,7.0,mat='trim',off=0.12)  # entablature
    for v in (-7.0,-3.5,0,3.5,7.0): s.column(-10.25,v,0.85,3.1,0.09)
    s.rail(((-10.35,-7.2),(-10.35,7.2)),0.9,1.85,n=15)
    s.steps(((-10.4,-7.35),(-10.4,7.35)),0.5,w=3.2,top=0.85,n=4)
    s.chimney(8.6,2.4,8.6,10.6,w=0.7,mat='wall')  # rear stove chimney, north slope
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.0m/total 15.6m from nomination form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
