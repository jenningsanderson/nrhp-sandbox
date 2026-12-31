#!/usr/bin/env python3
"""Kalihi Fire Station (80001278). Evidence: 1924 G.R. Miller Spanish Mission fire station, 1742 N. King St.: two-story cream stucco, red-tile hipped roof with enclosed eaves, ~60 ft hose tower with single long thin louver per side and paired round-arched louvers with iron balconies near top, second-story round-arched central window flanked by three rectangular windows each side with iron balcony, apparatus bay + pedestrian door at grade, jalousie windows. Kitchen-shop at left rear excluded from nomination. Photos: front from south + outbuilding view viewed (Photos PDF pp.1-4).
Local frame u at 65 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "80001278"; NAME = 'Kalihi Fire Station'
GERS = "db0135a1-8e89-44e6-80ac-47de1f09532f"
FOOTPRINTS=[
 {'gersId': 'db0135a1-8e89-44e6-80ac-47de1f09532f', 'version': 4, 'outline': [[-157.8756513, 21.3420608], [-157.8757554, 21.3421053], [-157.8758449, 21.3419238], [-157.8757408, 21.3418793], [-157.8756513, 21.3420608]]},
]
ANG = 65; EAVE = 7.2; TOTAL = 18.3
WALL = [0.93, 0.88, 0.76, 1]; ROOF = [0.55, 0.30, 0.22, 1]
ACCENT = [0.2, 0.18, 0.16, 1]; TEXTURE = "stucco"
ANCHOR = (-157.8757481, 21.3419923)
WKB = "010300000001000000050000006506e05505bc63c05c3eed4b915735407449303006bc63c0cc49833694573540ca3be2eb06bc63c05bb9725188573540bbf8911106bc63c0ebaddc66855735406506e05505bc63c05c3eed4b91573540"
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
    # Stage 5 fix: low tower cap + balustrade, tower louvers/balconies,
    # enclosed-eave overhang, even 3+3 spacing, jalousie slats.
    s.walls(-11.1,11.1,-6.0,6.0,0,EAVE)
    s.roof_hip(-11.1,11.1,-6.0,6.0,EAVE,10.3,inset=4.6,over=0.6)
    s.box(-10.2,-6.2,0.8,5.6,0,17.1,"wall")           # hose tower, SW rear
    s.band(-10.2,-6.2,0.8,5.6,16.75,17.1,mat="trim",off=0.14)
    s.pyramid(-8.2,3.2,1.7,2.1,17.1,TOTAL)            # low cap, not steep pyramid
    for seg in (((-10.3,0.7),(-6.1,0.7)),((-6.1,5.7),(-10.3,5.7)),
                ((-10.3,5.7),(-10.3,0.7)),((-6.1,0.7),(-6.1,5.7))):
        s.rail(seg,17.1,17.75,n=7)                    # tower-top balustrade
    front=((-11.1,-6.0),(11.1,-6.0)); rear=((11.1,6.0),(-11.1,6.0))
    s.win(front,0.40,4.6,0.0,4.0,"door")              # apparatus bay
    s.win(front,0.84,1.3,0.0,2.9,"door")              # pedestrian door
    for t in (0.10,0.20,0.30,0.70,0.80,0.90):         # even 3 + 3
        sash(front,t,1.1,4.55,6.65,rows=4)            # jalousie slats
    s.win(front,0.50,1.7,4.35,6.85,"arch")            # central arch, enlarged
    for seg in (front,rear):
        for t in (0.15,0.85): sash(seg,t,1.0,1.2,3.0,rows=4)
    for seg in (((-11.1,6.0),(-11.1,-6.0)),((11.1,-6.0),(11.1,6.0))):
        for t in (0.3,0.7):
            sash(seg,t,1.0,1.2,3.0,rows=4); sash(seg,t,1.0,4.55,6.65,rows=4)
    # tower: long thin louver per side, paired arched louvers + iron balconies
    for seg in (((-10.2,0.8),(-6.2,0.8)),((-6.2,5.6),(-10.2,5.6)),
                ((-10.2,5.6),(-10.2,0.8)),((-6.2,0.8),(-6.2,5.6))):
        sash(seg,0.5,0.55,8.2,12.6,rows=6)
        s.win(seg,0.36,0.72,13.6,15.4,"arch"); s.win(seg,0.64,0.72,13.6,15.4,"arch")
    s.box(-10.0,-6.4,-0.15,0.8,13.35,13.55,"trim")    # tower balcony slab (front)
    s.rail(((-10.0,-0.1),(-6.4,-0.1)),13.55,14.35,n=9)
    s.band(-11.1,11.1,-6.0,6.0,0,0.5,mat="accent",off=0.07)
    s.band(-11.1,11.1,-6.0,6.0,6.7,EAVE,mat="trim",off=0.17)  # enclosed eaves
    s.brackets(front,6.7,n=16)
    s.box(-2.3,2.3,-7.15,-6.0,4.15,4.35,"trim")       # central iron balcony
    s.rail(((-2.3,-7.1),(2.3,-7.1)),4.35,5.2,n=13)
    s.brackets(((-2.3,-7.0),(2.3,-7.0)),4.15,n=5)
    for u in (-10.9,10.9): s.box(u-0.25,u+0.25,-6.25,-5.85,0,EAVE,"trim")
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 7.2 m / total 18.3 m; see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; see README"}))
