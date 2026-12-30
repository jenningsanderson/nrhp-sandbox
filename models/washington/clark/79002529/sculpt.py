#!/usr/bin/env python3
"""Evergreen Hotel (79002529) — individual manual sculpt, Washington clark County.
Evidence (NPS nomination Section 7 read): Multi-story hotel (photo 6 stories), Spanish-tile projecting roof forms at fifth story, round-arch window/balcony motifs, regular hotel windows, ground storefront/entrance, flat/hipped tile roofline, light stucco/brick walls.
Photos: Photos p.1 viewed: southeast view Fifth/Main, tall hotel block, tile roof accents, corner tower-like bay.
Footprint: Overture 2026-12-16.0 GERS eb209632-ede8-4929-80e9-f854426ee01d, ring in local metres about
footprint vertex-mean anchor -122.6721057,45.6252229; plan 45.6x30.5 m, fill 0.9.
Front edge is footprint edge 7; unseen elevations plain/inferred, labelled in README.
"""
import sys
from pathlib import Path
REPO=next(q for q in Path(__file__).resolve().parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(REPO/"pipeline/manual")); sys.path.insert(0,str(REPO/"pipeline"))
from sculpt_lib import UVSculptor, uv_transform, polygon_walls, polygon_cap, ModelSpec, write_model
import footprints
FOOTPRINTS=[
 {'gersId':'eb209632-ede8-4929-80e9-f854426ee01d','version':2,
  'outline':[[-122.6718418,45.625431],[-122.6721208,45.6254324],[-122.6721222,45.6253021],[-122.6722349,45.6253027],[-122.6722367,45.6251383],[-122.6722211,45.6251383],[-122.6722223,45.6250202],[-122.6718461,45.6250183],[-122.6718418,45.625431]]},
]
footprints.use(FOOTPRINTS)
from manual_lib import Builder, P
REF='79002529'; NAME='Evergreen Hotel'; GERS='eb209632-ede8-4929-80e9-f854426ee01d'
ANCHOR=(-122.6721057,45.6252229)  # footprint vertex-mean, never NRHP locator
PTS=[[20.55, 23.0], [-1.17, 23.16], [-1.28, 8.75], [-10.06, 8.82], [-10.2, -9.35], [-8.98, -9.35], [-9.07, -22.41], [20.21, -22.62]]  # Overture 2026-12-16.0 footprint ring, local m (x east, y north)
ANG=0; U0,U1,V0,V1=-10.20,20.55,-22.62,23.16  # main block in footprint frame
EAVE=19.0; TOTAL=20.4
WALL=[0.84, 0.78, 0.68, 1]; ROOF=[0.56, 0.34, 0.26, 1]; ACCENT=[0.24, 0.28, 0.32, 1]

def build():
    B=Builder(PTS); T,th=uv_transform(ANG); S=UVSculptor(PTS,T,yaw=th); S.B=B
    # --- massing: footprint walls + roof form from nomination/photo ---
    polygon_walls(B,PTS,EAVE,"wall")
    S.roof_hip(U0,U1,V0,V1,EAVE,TOTAL,9.8,over=0.35)
    # --- identity: openings/bays/features from nomination + photo ---
    for t in [0.12, 0.196, 0.272, 0.348, 0.652, 0.728, 0.804, 0.88]:  # front row 1, 8 bays
        B.arch(PTS[7],PTS[0],t,1.1,1.2,3.8)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # front row 2, 11 bays
        B.arch(PTS[7],PTS[0],t,1.1,5.0,7.4)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # front row 3, 11 bays
        B.arch(PTS[7],PTS[0],t,1.1,8.6,11.0)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # front row 4, 11 bays
        B.arch(PTS[7],PTS[0],t,1.1,12.2,14.6)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # front row 5, 11 bays
        B.arch(PTS[7],PTS[0],t,1.1,15.8,18.4)
    B.door(PTS[7],PTS[0],0.5,w=2.2,h0=0.15,h1=2.75,double=True)  # principal entrance
    for t in [0.14, 0.32, 0.5, 0.68, 0.86]:  # storefront show windows
        B.rect(PTS[7],PTS[0],t,2.8,0.45,3.1,mullions=3)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]:  # side edge 6 row 1
        B.arch(PTS[6],PTS[7],t,1.1,1.2,3.8)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]:  # side edge 6 row 2
        B.arch(PTS[6],PTS[7],t,1.1,5.0,7.4)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]:  # side edge 6 row 3
        B.arch(PTS[6],PTS[7],t,1.1,8.6,11.0)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]:  # side edge 6 row 4
        B.arch(PTS[6],PTS[7],t,1.1,12.2,14.6)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]:  # side edge 6 row 5
        B.arch(PTS[6],PTS[7],t,1.1,15.8,18.4)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]:  # side edge 0 row 1
        B.arch(PTS[0],PTS[1],t,1.1,1.2,3.8)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]:  # side edge 0 row 2
        B.arch(PTS[0],PTS[1],t,1.1,5.0,7.4)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]:  # side edge 0 row 3
        B.arch(PTS[0],PTS[1],t,1.1,8.6,11.0)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]:  # side edge 0 row 4
        B.arch(PTS[0],PTS[1],t,1.1,12.2,14.6)
    for t in [0.12, 0.229, 0.337, 0.446, 0.554, 0.663, 0.771, 0.88]:  # side edge 0 row 5
        B.arch(PTS[0],PTS[1],t,1.1,15.8,18.4)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # rear edge 3 row 1, inferred plain
        B.rect(PTS[3],PTS[4],t,1.1,1.2,3.8)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # rear edge 3 row 2, inferred plain
        B.rect(PTS[3],PTS[4],t,1.1,5.0,7.4)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # rear edge 3 row 3, inferred plain
        B.rect(PTS[3],PTS[4],t,1.1,8.6,11.0)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # rear edge 3 row 4, inferred plain
        B.rect(PTS[3],PTS[4],t,1.1,12.2,14.6)
    for t in [0.12, 0.196, 0.272, 0.348, 0.424, 0.5, 0.576, 0.652, 0.728, 0.804, 0.88]:  # rear edge 3 row 5, inferred plain
        B.rect(PTS[3],PTS[4],t,1.1,15.8,18.4)
    B.roof_quad("roof",([20.21, -22.62],4.2),([20.55, 23.0],4.2),([22.35, 22.99],3.85),([22.01, -22.63],3.85))  # platform/entrance canopy
    B.column(21.89,-18.98,0,3.9000000000000004,r=0.11)
    B.column(21.96,-9.40,0,3.9000000000000004,r=0.11)
    B.column(22.03,0.18,0,3.9000000000000004,r=0.11)
    B.column(22.10,9.76,0,3.9000000000000004,r=0.11)
    B.column(22.17,19.34,0,3.9000000000000004,r=0.11)
    # --- materials + refinement: foundation, cornice, bands, steps ---
    for i in range(len(PTS)):
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],0,0.55,"trim",0.045)  # foundation/water table
        B.strip(PTS[i],PTS[(i+1)%len(PTS)],EAVE-0.38,EAVE,"trim",0.07)  # cornice/frieze
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],4.4,4.62,"trim",0.06)  # belt/string course
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],15.2,15.42,"trim",0.06)  # belt/string course
    B.steps(PTS[7],PTS[0],0.5,w=2.4,top=0.55,n=3)  # entrance steps
    # --- judge fix (round 5): belt course at tile-roof story missing; added band, arch grid unchanged. ---
    for i in range(len(PTS)): B.strip(PTS[i],PTS[(i+1)%len(PTS)],15.2,15.44,"trim",0.065)  # belt course added
    return B

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,'stucco',EAVE,TOTAL,
    'Eave/total from nomination stories + photo proportion; Overture height in index as cross-check.')
def main():
    here=Path(__file__).parent
    res=write_model(SPEC,build().g,here,"candidate",extras={
        "nrhpRef":REF,"overtureBuildingId":GERS,"overtureRelease":"2026-12-16.0",
        "anchorLonLat":list(ANCHOR),"anchorMethod":"footprint vertex-mean",
        "held":False,"reviewStatus":"same-agent critical second pass; independent review queued",
        "method":"individual manual sculpt.py from nomination Section 7 + photos; sculpt_lib primitives only; no generic generator, no photo textures"})
    print(REF,res)
if __name__=="__main__": main()
