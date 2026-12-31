#!/usr/bin/env python3
"""Oakley, George D., House (84000249). Single-story masonry English-cottage house with below-grade second story, asymmetrical south facade, alcove entry between outset gable-roofed wing and large dog-leg lava-rock chimney with metal 'O', triples of diamond-paned lead-glass casements right of chimney and in wing, attached garage with lattice wall left of wing, mock half-timbers in wing gable, lateral asphalt gable roof with overhanging rounded thatch-like eaves. Front photo from SE + interiors viewed; B/W, colours assumed.
Local frame u at 0 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "84000249"; NAME = 'Oakley, George D., House'
GERS = "e91a20e3-2614-4702-b36d-ac5f54e7c347"
FOOTPRINTS=[
 {'gersId': 'e91a20e3-2614-4702-b36d-ac5f54e7c347', 'version': 4, 'outline': [[-157.824952, 21.304291], [-157.824952, 21.304374], [-157.825092, 21.304374], [-157.825092, 21.304291], [-157.824952, 21.304291]]},
]
ANG = 0; EAVE = 3.4; TOTAL = 7.6
WALL = [0.9, 0.86, 0.76, 1]; ROOF = [0.44, 0.38, 0.32, 1]
ACCENT = [0.33, 0.27, 0.22, 1]; TEXTURE = "stucco"
ANCHOR = (-157.825022, 21.3043325)
WKB = "01030000000100000005000000a298bc0166ba63c09677d503e64d3540a298bc0166ba63c0b1c05774eb4d35401f86562767ba63c0b1c05774eb4d35401f86562767ba63c09677d503e64d3540a298bc0166ba63c09677d503e64d3540"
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
    def diamond(seg,t,w,h0,h1):
        s.win(seg,t,w,h0,h1)
        a,b=s.T(*seg[0]),s.T(*seg[1])
        s.B.poly(a,b,t,w,[(-.5,h0),(.40,h1),(.5,h1),(-.40,h0)],"trim",0.095)
        s.B.poly(a,b,t,w,[(-.5,h1),(.40,h0),(.5,h0),(-.40,h1)],"trim",0.095)
    # Stage 5 fix: vertical dog-leg lava chimney with metal O + small
    # window, diamond casement triples, half-timbered outset wing, alcove
    # entry, garage lattice wall, rounded thatch-like eaves.
    s.walls(-7.3,7.3,-4.6,4.6,0,EAVE)
    s.roof_gable(-7.3,7.3,-4.6,4.6,EAVE,6.0,axis="u",over=0.95)
    s.walls(-5.6,-1.6,-5.3,-0.8,0,3.55)               # outset wing
    s.roof_gable(-5.6,-1.6,-5.3,-0.8,3.55,6.1,axis="v",over=0.7,gable="wall")
    # rounded thatch eave rolls
    s.band(-7.3,7.3,-4.6,4.6,3.05,3.5,mat="roof",off=0.34)
    s.band(-5.6,-1.6,-5.3,-0.8,3.2,3.62,mat="roof",off=0.3)
    # dog-leg lava-rock chimney: tapered stacked masses, vertical
    s.box(0.0,1.9,-5.45,-3.4,0,2.6,"accent")
    s.box(0.12,1.78,-5.35,-3.5,2.6,5.2,"accent")
    s.box(0.28,1.62,-5.22,-3.62,5.2,7.15,"accent")
    s.box(0.05,1.85,-5.42,-3.42,7.15,7.42,"trim")
    s.box(0.45,1.45,-4.85,-3.95,7.42,TOTAL,"accent")
    for h in (1.3,3.9,6.2):                            # lava coursing lines
        s.box(-0.03,1.93,-5.5,-5.38,h,h+0.14,"trim")
    chim=((0.0,-5.45),(1.9,-5.45))
    s.win(chim,0.5,0.95,4.35,5.3,"disc")               # metal O
    sash(chim,0.5,0.5,2.9,3.65,rows=2)                 # small chimney window
    front=((-7.3,-4.6),(7.3,-4.6)); wingfront=((-5.6,-5.3),(-1.6,-5.3))
    rear=((7.3,4.6),(-7.3,4.6)); sideE=((7.3,-4.6),(7.3,4.6)); sideW=((-7.3,4.6),(-7.3,-4.6))
    # alcove entry between wing and chimney, gablet over door
    s.box(-1.55,-0.05,-5.35,-4.6,0,3.0,"wall")
    s.roof_gable(-1.55,-0.05,-5.35,-4.6,3.0,3.95,axis="v",over=0.3)
    s.win(((-1.55,-5.35),(-0.05,-5.35)),0.5,1.05,0.12,2.5,"door")
    for t in (0.70,0.80,0.90):                         # diamond triples R of chimney
        diamond(front,t,0.78,1.05,2.6)
    for t in (0.25,0.5,0.75):                          # diamond triple in wing
        diamond(wingfront,t,0.78,1.05,2.6)
    for t in (0.25,0.55,0.85):
        sash(rear,t,1.1,1.0,2.6,rows=3); sash(sideE,t,0.95,1.0,2.6,rows=3)
    diamond(sideE,0.5,0.9,1.0,2.6)
    sash(sideW,0.5,1.4,0.7,2.6,rows=3)
    # mock half-timbers in wing gable (diagonal + vertical + horizontal)
    a,b=s.T(*wingfront[0]),s.T(*wingfront[1])
    for (x0,x1) in ((-0.5,-0.05),(0.05,0.5)):
        s.B.poly(a,b,0.5,4.0,[(x0,3.62),(x1,5.35),(x1+0.045,5.35),(x0+0.045,3.62)],"accent",0.1)
    for u in (-5.35,-3.6,-1.85):
        s.box(u-0.11,u+0.11,-5.44,-5.2,3.55,5.3,"accent")
    s.box(-5.5,-1.7,-5.44,-5.2,4.3,4.5,"accent")
    # garage lattice wall left of wing
    gar=((-7.3,-4.85),(-5.65,-4.85))
    s.box(-7.3,-5.65,-4.95,-4.6,0,2.95,"wall")
    ga,gb=s.T(*gar[0]),s.T(*gar[1])
    for k in range(5):
        t=0.08+0.21*k
        s.B.poly(ga,gb,t,1.65,[(-.5,0.25),(.28,2.8),(.5,2.8),(-.28,0.25)],"accent",0.1)
        s.B.poly(ga,gb,t,1.65,[(-.5,2.8),(.28,0.25),(.5,0.25),(-.28,2.8)],"accent",0.1)
    s.box(-7.35,-5.6,-5.0,-4.55,2.95,3.15,"roof")
    # below-grade story hinted at foundation with small windows
    s.band(-7.3,7.3,-4.6,4.6,0,0.85,mat="accent",off=0.08)
    for t in (0.18,0.82):
        sash(front,t,0.7,0.25,0.7,rows=2)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 3.4 m / total 7.6 m; see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; see README"}))
