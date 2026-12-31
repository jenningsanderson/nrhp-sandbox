#!/usr/bin/env python3
"""Sinclair, Dr. Archibald Neil, House (83003557). Two-story Colonial Revival wood-frame house (2811 sq ft), horizontal lap siding, wide trim, 8/1 double-hung sash, east verandah wrapping south side with balcony above, two covered porches with Doric columns, lava-rock/redwood-pile foundation, gabled moderate-pitch asphalt roof with wide eaves (continuation sheet). Photos: front (looking north) and rear exterior + interiors viewed; B/W, colours assumed.
Local frame u at 52 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "83003557"; NAME = 'Sinclair, Dr. Archibald Neil, House'
GERS = "4ca2d685-73df-47c7-8814-5409968fb9b6"
FOOTPRINTS=[
 {'gersId': '4ca2d685-73df-47c7-8814-5409968fb9b6', 'version': 4, 'outline': [[-157.816089, 21.311227], [-157.816, 21.311163], [-157.815892, 21.311293], [-157.815981, 21.311357], [-157.816089, 21.311227]]},
]
ANG = 52; EAVE = 6.2; TOTAL = 8.8
WALL = [0.93, 0.91, 0.85, 1]; ROOF = [0.42, 0.40, 0.38, 1]
ACCENT = [0.34, 0.41, 0.39, 1]; TEXTURE = "clapboard"
ANCHOR = (-157.8159905, 21.31126)
WKB = "0103000000010000000500000003b4ad661dba63c0d7a19a92ac4f3540273108ac1cba63c0aab9dc60a84f35402d228ac91bba63c04679e6e5b04f354009a52f841cba63c07461a417b54f354003b4ad661dba63c0d7a19a92ac4f3540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, footprint_from_wkb, uv_transform,
                        ModelSpec, write_model, Builder, install_panelization)

install_panelization(Builder, [True, 2.6])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th)
    def sash(seg,t,w,h0,h1,rows=3):
        s.win(seg,t,w,h0,h1)
        a,b=s.T(*seg[0]),s.T(*seg[1])
        for k in range(1,rows):
            if rows==2 and k==1: continue
            h=h0+(h1-h0)*k/rows
            s.B.poly(a,b,t,w,[(-.5,h-.03),(.5,h-.03),(.5,h+.03),(-.5,h+.03)],"trim",0.095)
    # Stage 5 fix: moderate-pitch gable (no hip slopes), fine 8/1 sash,
    # enclosed sliding-glass verandah, balcony, Doric columns, foundation.
    s.walls(-8.0,8.0,-3.5,5.5,0,EAVE)
    s.roof_gable(-8.0,8.0,-3.5,5.5,EAVE,8.6,axis="u",over=0.85)
    s.walls(-2.5,2.5,-3.5,1.0,0,6.8)                  # front cross-gable
    s.roof_gable(-2.5,2.5,-3.5,1.0,6.8,TOTAL,axis="v",over=0.6)
    s.box(-8.0,8.0,-5.8,-3.5,0,0.35,"trim")           # verandah deck
    s.box(-8.0,8.0,-5.9,-3.4,3.05,3.32,"roof")        # balcony deck / verandah roof
    s.roof_shed_v(3.0,8.0,-5.9,-3.5,2.7,3.32,over=0.15)
    front=((-8.0,-3.5),(8.0,-3.5)); rear=((8.0,5.5),(-8.0,5.5))
    sideW=((-8.0,5.5),(-8.0,-3.5)); sideE=((8.0,-3.5),(8.0,5.5))
    for t in (0.14,0.30,0.70,0.86):
        sash(front,t,0.95,0.85,2.75,rows=4)           # 8/1 double-hung
        sash(front,t,0.95,3.95,5.85,rows=4)
    s.win(front,0.5,1.4,0.35,2.9,"door"); sash(front,0.5,0.95,3.95,5.85,rows=4)
    for t in (0.25,0.55,0.85):
        sash(sideW,t,0.92,0.85,2.75,rows=4); sash(sideW,t,0.92,3.95,5.85,rows=4)
        sash(sideE,t,0.92,0.85,2.75,rows=4); sash(sideE,t,0.92,3.95,5.85,rows=4)
        sash(rear,t,0.92,0.85,2.75,rows=4); sash(rear,t,0.92,3.95,5.85,rows=4)
    # enclosed verandah: sliding glass panels/doors between Doric columns
    ver=((-8.0,-5.55),(8.0,-5.55))
    for t in (0.10,0.26,0.42,0.58,0.74,0.90):
        sash(ver,t,2.05,0.5,2.95,rows=3)
    for u in (-7.6,-4.8,-1.6,1.6,4.8,7.6):
        s.column(u,-5.55,0.35,3.05,r=0.24,mat="trim") # thickened Doric
        s.box(u-0.34,u+0.34,-5.89,-5.21,2.82,3.05,"trim")
    s.rail(((-8.0,-5.75),(8.0,-5.75)),3.32,4.3,n=27)  # balcony rail
    s.rail(((-8.0,-5.75),(-8.0,-3.5)),3.32,4.3,n=5)
    s.rail(((8.0,-3.5),(8.0,-5.75)),3.32,4.3,n=5)
    s.steps(((-8.0,-5.8),(8.0,-5.8)),0.5,w=2.4,top=0.35,n=2)
    # second (west) covered porch on Doric columns
    s.box(-9.7,-8.0,-1.5,1.5,2.95,3.2,"roof")
    for v in (-1.3,1.3): s.column(-9.5,v,0,2.95,r=0.22,mat="trim")
    s.win(sideW,0.5,1.3,0.2,2.8,"door")
    # lava-rock foundation + redwood piles
    s.band(-8.0,8.0,-3.5,5.5,0,0.9,mat="accent",off=0.09)
    for u in (-7.0,-3.5,0.0,3.5,7.0):
        s.box(u-0.16,u+0.16,-5.75,-5.4,0,0.4,"accent")
    s.band(-8.0,8.0,-3.5,5.5,5.95,6.2,mat="trim",off=0.11)  # wide trim/eave
    s.brackets(front,5.95,n=14)
    for u in (-6.4,-3.2,3.2,6.4):
        s.box(u-0.17,u+0.17,-3.64,-3.36,0,EAVE,"trim")     # wide corner trim
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 6.2 m / total 8.8 m; see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; see README"}))
