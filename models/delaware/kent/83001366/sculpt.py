#!/usr/bin/env python3
"""Thomas Davis House (DE 6, Kenton).
Evidence: Text K-1323: c.1790 Federal 'brick, 5-bay, 2-story, center-hall', Flemish bond facade five-course belt course, 12/12 first floor 8/12 second, center door six panels five-light transom, Colonial-Revival entrance portico, gable-end interior chimneys; rear wing c.1840 Greek Revival low gable corbelled cornice common bond, low enclosed porch west side of rear wing, open porch rear. Photos NE/SE: 5-bay facade portico, attic windows gable ends, rear wing with tall chimney and enclosed side porch.
MATCH: REASSIGNED, identity medium-low: top ML a5445d07 1190.1m2 score59.3 dist10.7m is merged farm complex (33.8x56.2m), not a house footprint; chosen deb64add 279.6m2 score30.0 dist99.5m, 20.0x13.9m OSM+ML rectangle south of complex = house+rear wing+porches merged, side strips unmodelled. No named candidate; rectangle could be a barn - flagged held, verify identity before publish.
Frame u at 7 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001366"; NAME="Thomas Davis House"; GERS="deb64add-9534-4676-8c96-3c7fc67e1663"
ANG=7; EAVE=6.6; TOTAL=10.4
WALL=[0.6, 0.34, 0.27, 1]; ROOF=[0.32, 0.32, 0.34, 1]; ACCENT=[0.18, 0.22, 0.2, 1]; TEXTURE="brick"
ANCHOR=(-75.65641916, 39.28662436)
FOOTPRINTS=[
 {'gersId': 'deb64add-9534-4676-8c96-3c7fc67e1663', 'version': 2, 'outline': [[-75.6563348, 39.286683], [-75.6565654, 39.2866612], [-75.6565457, 39.2865364], [-75.6563151, 39.2865582], [-75.6563348, 39.286683]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("01030000000100000005000000824ead6301ea52c0daa84e07b2a44340da2be22a05ea52c01c846f50b1a44340157541d804ea52c08a8e8939ada44340be970c1101ea52c048b368f0ada44340824ead6301ea52c0daa84e07b2a44340",-75.65641916,39.28662436)
T,_th=uv_transform(ANG)

def massing(s):
    s.box(-9.2,5.2,-8.6,5.8,0,0.4,mat='trim')
    s.walls(-9.0,5.0,-3.5,5.6,0,6.6); s.roof_gable(-9.0,5.0,-3.5,5.6,6.6,9.6,axis="u",over=0.4)
    s.walls(-6.0,2.0,-8.4,-3.5,0,5.8); s.roof_gable(-6.0,2.0,-8.4,-3.5,5.8,8.2,axis="v",over=0.3)
    # Stage 5: long low enclosed porch the full west side of the rear wing
    # (SE photo): pale horizontal siding, not brick, under a shallow shed
    # metal roof sloping down away from the wing. Identity/footprint of the
    # merged rectangle remains unverified -- geometry only, still held.
    s.walls(-9.0,-6.0,-8.4,-3.5,0,2.55,mat='trim'); s.roof_shed_u(-9.0,-6.0,-8.4,-3.5,2.55,3.45,over=0.22)
def openings(s):
    W=lambda p,q,ts,w,h0,h1,k="rect": [s.win((p,q),t,w,h0,h1,k) for t in ts]
    W((-9.0,5.6),(5.0,5.6),[0.14,0.32,0.68,0.86],1.05,0.9,3.1)
    W((-9.0,5.6),(5.0,5.6),[0.14,0.32,0.5,0.68,0.86],1.0,4.0,6.0)
    W((-9.0,5.6),(5.0,5.6),[0.5],1.2,0.4,3.1,"door")
    W((-9.0,5.6),(-9.0,-3.5),[0.35,0.7],0.9,1.0,3.0); W((-9.0,5.6),(-9.0,-3.5),[0.35,0.7],0.85,4.1,5.9)
    W((5.0,-3.5),(5.0,5.6),[0.35,0.7],0.9,1.0,3.0); W((5.0,-3.5),(5.0,5.6),[0.35,0.7],0.85,4.1,5.9)
    W((2.0,-8.4),(-6.0,-8.4),[0.3,0.7],0.95,1.0,2.9); W((2.0,-8.4),(-6.0,-8.4),[0.3,0.7],0.9,3.8,5.4)
    # enclosed-porch west face: regular window band + door at the far end,
    # per SE photo (single, triple band, door); spacing kept even.
    W((-9.0,-3.5),(-9.0,-8.4),[0.18,0.42,0.58,0.74],0.95,0.95,2.15)
    W((-9.0,-3.5),(-9.0,-8.4),[0.92],0.9,0.05,2.2,"door")
    # Stage 5: paired small attic windows in both gable ends (NE/SE photos
    # show two, flanking the ridge line, on the west gable).
    for v in (0.15,1.95):
        s.win(((-9.0,v+0.32),(-9.0,v-0.32)),0.5,0.55,7.25,8.05)  # west gable
        s.win(((5.0,v-0.32),(5.0,v+0.32)),0.5,0.55,7.25,8.05)    # east gable
def refine(s):
    # Stage 5: prominent pale shutters flanking every facade window, both
    # floors (NE photo), aligned to the coded 5-bay centres.
    for t in (0.14,0.32,0.68,0.86):
        u=-9.0+14.0*t
        for du in (-0.82,0.82): s.box(u+du-0.24,u+du+0.24,5.6,5.74,0.9,3.1,mat='trim')
    for t in (0.14,0.32,0.5,0.68,0.86):
        u=-9.0+14.0*t
        for du in (-0.8,0.8): s.box(u+du-0.23,u+du+0.23,5.6,5.74,4.0,6.0,mat='trim')
    s.band(-9.0,5.0,-3.5,5.6,3.35,3.6,mat='wall',off=0.09)
    s.band(-9.0,5.0,-3.5,5.6,6.3,6.6,mat='trim',off=0.09)
    s.roof_gable(-3.9,-0.1,5.6,7.5,3.65,4.65,axis="v",over=0.12)
    s.column(-3.55,7.2,0.4,3.65,0.13); s.column(-0.45,7.2,0.4,3.65,0.13)
    s.steps(((-9.0,7.5),(5.0,7.5)),0.5,w=2.2,top=0.4,n=3)
    s.chimney(-8.4,1.05,8.0,10.4,w=1.0,mat='wall'); s.chimney(4.4,1.05,8.0,10.2,w=0.95,mat='wall')
    s.chimney(-2.0,-7.8,7.0,9.4,w=0.85,mat='wall')

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.6/ridge 9.6m, chimneys 10.4m from Photos; Overture height 4.32m below eave, not used.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
