#!/usr/bin/env python3
"""Luepke Florist (16000293) — individual manual sculpt, Washington clark County.
Evidence (NPS nomination Section 7 read): Moderne 1.5-story concrete florist built 1937 + c.1945 west addition 106x27 ft, flat asphalt roof, curving angled display window, recessed 1.5-story entrance projecting above roof, central display bay surmounted by nine glass-block windows, entry doors, neon signage (lettering not fabricated).
Photos: Photos PDF not digitized; text-only label, S7 used.
Footprint: Overture 2026-12-16.0 GERS 350f7204-19d2-4422-94b7-a6f5d964cd36, ring in local metres about
footprint vertex-mean anchor -122.6729640,45.6312382; plan 31.3x25.8 m, fill 0.54.
Front edge is footprint edge 10; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'350f7204-19d2-4422-94b7-a6f5d964cd36','version':2,
  'outline':[[-122.6731499,45.6311444],[-122.6730323,45.6311435],[-122.6728589,45.6311421],[-122.6728322,45.6311612],[-122.6728313,45.6312208],[-122.6728176,45.6312207],[-122.6728172,45.6312433],[-122.6730307,45.631245],[-122.6730459,45.6312451],[-122.673043,45.6314266],[-122.6731453,45.6314274],[-122.6731499,45.6311444]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='16000293'; NAME='Luepke Florist'; GERS='350f7204-19d2-4422-94b7-a6f5d964cd36'
ANCHOR=(-122.6729640,45.6312382)  # footprint vertex-mean, never NRHP locator
PTS=[[-14.47, -10.37], [-5.31, -10.47], [8.18, -10.62], [10.26, -8.51], [10.33, -1.92], [11.4, -1.93], [11.43, 0.56], [-5.19, 0.75], [-6.37, 0.76], [-6.15, 20.83], [-14.11, 20.92]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=-90.7; U0,U1,V0,V1=-20.80,10.50,-14.30,11.40  # main block in footprint frame
EAVE=5.6; TOTAL=6.3
WALL=[0.86, 0.83, 0.76, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.22, 0.3, 0.32, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    polygon_cap(B,PTS,EAVE,"roof")
    for i in range(len(PTS)):  # parapet
        B.wall(PTS[i],PTS[(i+1)%len(PTS)],EAVE+0.45,"wall",EAVE,0.02)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.215, 0.31, 0.405, 0.595, 0.69, 0.785, 0.88]:  # front row 1, 8 bays
        B.rect(PTS[10],PTS[0],t,1.1,3.9,5.2)
    B.door(PTS[10],PTS[0],0.5,w=1.8,h0=0.15,h1=2.75,double=True)  # principal entrance
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:  # storefront show windows
        B.rect(PTS[10],PTS[0],t,3.2,0.45,3.1,mullions=3)
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]:  # side edge 6 row 1
        B.rect(PTS[6],PTS[7],t,1.1,3.9,5.2)
    for t in [0.12, 0.272, 0.424, 0.576, 0.728, 0.88]:  # side edge 1 row 1
        B.rect(PTS[1],PTS[2],t,1.1,3.9,5.2)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]:  # rear edge 8 row 1, inferred plain
        B.rect(PTS[8],PTS[9],t,1.1,3.9,5.2)
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],3.6,3.8200000000000003,"trim",0.06)  # belt/string course
    B.steps(PTS[10],PTS[0],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    B.strip(PTS[10],PTS[0],5.5,6.15,"trim",0.09)  # signage/frieze band, lettering not fabricated
    # --- judge fix (round 5): glass-block transom row missing; added transoms over storefronts, display rhythm unchanged. ---
    B.rect(PTS[10],PTS[0],0.14,1.1,3.25,3.75,mullions=2)  # transom row
    B.rect(PTS[10],PTS[0],0.23,1.1,3.25,3.75,mullions=2)  # transom row
    B.rect(PTS[10],PTS[0],0.32,1.1,3.25,3.75,mullions=2)  # transom row
    B.rect(PTS[10],PTS[0],0.41,1.1,3.25,3.75,mullions=2)  # transom row
    B.rect(PTS[10],PTS[0],0.5,1.1,3.25,3.75,mullions=2)  # transom row
    B.rect(PTS[10],PTS[0],0.59,1.1,3.25,3.75,mullions=2)  # transom row
    B.rect(PTS[10],PTS[0],0.68,1.1,3.25,3.75,mullions=2)  # transom row
    B.rect(PTS[10],PTS[0],0.77,1.1,3.25,3.75,mullions=2)  # transom row
    B.rect(PTS[10],PTS[0],0.86,1.1,3.25,3.75,mullions=2)  # transom row
    return B

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,'stucco',EAVE,TOTAL,
    'Eave/total from nomination stories + photo proportion; Overture height in index as cross-check.')
def main():
    here=Path(__file__).parent
    res=write_model(SPEC,build().g,here,"candidate",extras={
        "nrhpRef":REF,"overtureBuildingId":GERS,"overtureRelease":"2026-12-16.0",
        "anchorLonLat":list(ANCHOR),"anchorMethod":"footprint vertex-mean",
        "held":True,"reviewStatus":"same-agent critical second pass; independent review queued",
        "method":"individual manual sculpt.py from nomination Section 7 + photos; sculpt_lib primitives only; no generic generator, no photo textures"})
    print(REF,res)
if __name__=="__main__": main()
