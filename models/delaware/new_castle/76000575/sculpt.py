#!/usr/bin/env python3
"""Brindley Farm (W of Wilmington at Barley Mill Rd. and Kennett Pike, Wilmington).
Evidence: Section 7: 'Crooked Billet is a five-bay, stone, two-and-a-half-story, eighteenth-century structure, with later rear wings and a modern side porch. A modern portico covers the central front door'; carriage house and bank barn are separate outbuildings (candidates 74c21f6b/064f4008 in polygon, NOT modelled - matched building only). Photo p.1 (east facade) viewed: five-bay stone front, two pedimented dormers, central pedimented portico, end chimney, glazed side porch at left.
MATCH: Top candidate chosen: Overture name 'Crooked Billet' - the historic/common name of Brindley Farm per nomination photo form ('Brindley Farm / Crooked Billet') and Section 7 - point-in-footprint, polygon-overlap 1.00, score 120.0, dist 0.0 m, area 299.8 m2. Identity confident. Complex: carriage house/barn flagged, not modelled.
Frame u at 21.8 deg from east, v 90 deg CCW; anchor = footprint ring vertex-mean, never the NRHP point. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="76000575"; NAME="Brindley Farm"; GERS="55ace96e-601e-4cdd-a602-cc0c97b26cb8"
ANG=21.8; EAVE=6.4; TOTAL=10.1
WALL=[0.48, 0.42, 0.36, 1]; ROOF=[0.3, 0.31, 0.34, 1]; ACCENT=[0.16, 0.2, 0.26, 1]; TEXTURE="stone"
ANCHOR=(-75.5927038, 39.770327433333335)
FOOTPRINTS=[
 {'gersId': '55ace96e-601e-4cdd-a602-cc0c97b26cb8', 'version': 2, 'outline': [[-75.5926188, 39.7704324], [-75.5928898, 39.7703485], [-75.5928417, 39.7702566], [-75.5927363, 39.7702893], [-75.5927247, 39.7702671], [-75.5926645, 39.7702857], [-75.5926725, 39.7703011], [-75.5925671, 39.7703338], [-75.5926188, 39.7704324]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000009000000aa3f6777ede552c0afe364879de2434072480fe8f1e552c0e60297c79ae243401f4d501ef1e552c09b43adc497e24340bbe93b64efe552c0b8fafbd698e2434003829433efe552c0a6d7c11c98e2434003401537eee552c0ca09c9b898e24340452fa358eee552c05249f83999e24340e0cb8e9eece552c07000474c9ae24340aa3f6777ede552c0afe364879de24340",-75.5927038,39.770327433333335)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-14.1,11.3,-3.1,8.3,0,0.35,mat='trim')
    s.walls(-8.0,7.0,-2.9,8.1,0,6.4); s.roof_gable(-8.0,7.0,-2.9,8.1,6.4,9.8,axis="u",over=0.4)
    s.walls(-13.9,-8.0,-2.9,8.1,0,5.6); s.roof_gable(-13.9,-8.0,-2.9,8.1,5.6,8.3,axis="u",over=0.35)
    s.walls(7.0,11.1,-3.7,8.1,0,5.6); s.roof_gable(7.0,11.1,-3.7,8.1,5.6,8.2,axis="u",over=0.35)
    s.walls(-4.1,1.4,-5.5,-2.9,0,5.2); s.roof_gable(-4.1,1.4,-5.5,-2.9,5.2,7.6,axis="v",over=0.3)

def openings(s):
    for u in (-6.0,-3.0,3.0,6.0):
        s.win(((u-0.85,8.1),(u+0.85,8.1)),0.5,1.15,0.9,3.1); s.win(((u-0.85,8.1),(u+0.85,8.1)),0.5,1.15,3.9,5.9)
    s.win(((-0.85,8.1),(0.85,8.1)),0.5,1.35,0.15,3.15,"door"); s.win(((-0.85,8.1),(0.85,8.1)),0.5,1.15,3.9,5.9)
    for u in (-11.0,9.0):
        s.win(((u-0.85,8.1),(u+0.85,8.1)),0.5,1.15,0.9,3.0); s.win(((u-0.85,8.1),(u+0.85,8.1)),0.5,1.1,3.7,5.3)
    for v in (0.0,4.5):
        s.win(((-13.9,v+0.85),(-13.9,v-0.85)),0.5,1.1,1.0,3.0); s.win(((11.1,v-0.85),(11.1,v+0.85)),0.5,1.1,1.0,3.0)
    for u in (-6,-2,3,8): s.win(((u+0.85,-3.4),(u-0.85,-3.4)),0.5,1.1,1.0,3.1)
    s.win(((0.4,-5.5),(-1.2,-5.5)),0.5,1.1,0.15,2.5,"door")

def refine(s):
    s.dormer(-3.0,7.35,'N',6.05,w=1.25,h=1.55,depth=1.5); s.dormer(3.0,7.35,'N',6.05,w=1.25,h=1.55,depth=1.5)
    s.chimney(-7.6,2.6,8.6,10.1,w=0.95); s.chimney(6.6,2.6,8.6,10.1,w=0.95); s.chimney(-13.4,2.6,7.2,9.0,w=0.85)
    # central pedimented portico (Photo p.1)
    s.box(-1.7,1.7,8.1,9.75,0,0.3,mat='trim')
    for u in (-1.45,1.45): s.column(u,9.5,0.3,3.35,0.13)
    s.roof_gable(-1.85,1.85,8.05,9.85,3.35,4.35,axis="v",over=0.12)
    # glazed modern side porch on east wing front
    s.walls(7.4,10.9,8.1,9.3,0.25,3.0,mat='accent',sides="NEW")
    s.box(7.25,11.05,8.0,9.45,3.0,3.22,mat='roof')
    s.band(-8.0,7.0,-2.9,8.1,6.12,6.4,mat='trim',off=0.09)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Two-and-a-half-story main section eave 6.4 m, ridge 9.8 m, chimneys to 10.1 m from Photo p.1; Overture height 5.23 m is below eave, not used.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
