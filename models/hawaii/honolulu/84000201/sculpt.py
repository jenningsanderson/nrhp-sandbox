#!/usr/bin/env python3
"""Dickey, C. W., House (84000201). One-story board-and-batten cottage (1926), prominent double-pitched hipped (Dickey) roof, overhanging eaves, exposed rafters, main body three bays with centred entry and pairs of six-light casements either side, shed-roofed wing (pantry/maid/garage, garage later enclosed) on Diamond Head side, shed-roofed ventilator midway up front roof, roof extending over front stoop on brackets, rear lanai, L-shaped bedroom wing. Front photo viewed; B/W, colours assumed.
Local frame u at 25 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "84000201"; NAME = 'Dickey, C. W., House'
GERS = "3c7da0e2-d088-45e4-9321-ee062c46c6dc"
FOOTPRINTS=[
 {'gersId': '3c7da0e2-d088-45e4-9321-ee062c46c6dc', 'version': 1, 'outline': [[-157.8185579, 21.2588852], [-157.8186641, 21.2588397], [-157.8186283, 21.2587659], [-157.8186088, 21.2587745], [-157.8185931, 21.2587437], [-157.818566, 21.2587548], [-157.818553, 21.2587366], [-157.8185026, 21.2587579], [-157.8185465, 21.2588448], [-157.81854, 21.2588473], [-157.8185579, 21.2588852]]},
]
ANG = 25; EAVE = 2.9; TOTAL = 5.6
WALL = [0.94, 0.92, 0.86, 1]; ROOF = [0.46, 0.40, 0.34, 1]
ACCENT = [0.32, 0.39, 0.36, 1]; TEXTURE = "clapboard"
ANCHOR = (-157.81857603, 21.258795040000003)
WKB = "0103000000010000000b0000003d4c56a031ba63c01e6beb4c4642354019fd0d7f32ba63c00d688e51434235409002fa3332ba63c0ecd1657b3e423540f806150b32ba63c0ec89ae0b3f423540662728ea31ba63c0c98bf1063d423540c3f352b131ba63c0daae2bc13d4235405ea10f9631ba63c03a47d38f3c4235401c565d2c31ba63c0e6142ef53d4235402bf86d8831ba63c05abd1ea743423540f94ecc7a31ba63c06c2810d1434235403d4c56a031ba63c01e6beb4c46423540"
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
    # Stage 5 fix: true double-pitched Dickey hip (steep upper, flared
    # lower, deep eaves, exposed rafters), centred entry, paired six-light
    # casements, board-and-batten walls, stoop brackets, rear lanai.
    s.walls(-6.2,5.8,-0.6,8.2,0,EAVE)
    s.roof_hip(-6.2,5.8,-0.6,8.2,2.5,3.35,inset=0.7,over=1.05)   # flared lower tier
    s.roof_hip(-5.1,4.7,0.5,7.1,3.3,TOTAL,inset=2.3,over=0.25)    # steep upper tier
    s.walls(-0.6,5.2,-6.9,-0.6,0,2.55)                            # shed wing
    s.roof_shed_v(-0.6,5.2,-6.9,-0.6,2.35,3.2,over=0.55)
    # shed ventilator centred on front slope, louvered
    s.box(-0.95,0.95,-0.5,1.4,4.3,5.1,"wall")
    s.roof_shed_v(-0.95,0.95,-0.5,1.4,4.95,5.5,over=0.3)
    sash(((-0.95,-0.5),(0.95,-0.5)),0.5,1.5,4.45,5.0,rows=3)
    front=((-6.2,-0.6),(5.8,-0.6)); wingfront=((-0.6,-6.9),(5.2,-6.9))
    rear=((5.8,8.2),(-6.2,8.2)); sideW=((-6.2,8.2),(-6.2,-0.6)); sideE=((5.8,-6.9),(5.8,8.2))
    s.win(front,0.5,1.25,0.15,2.45,"door")             # centred entry
    for t in (0.17,0.29,0.71,0.83):                   # paired six-light casements
        sash(front,t,0.82,0.95,2.35,rows=3)
    for t in (0.28,0.68):
        sash(wingfront,t,1.05,0.75,2.25,rows=3)
    for t in (0.22,0.5,0.78):
        sash(rear,t,1.1,0.65,2.35,rows=3); sash(sideW,t,0.95,0.85,2.35,rows=3)
    sash(sideE,0.72,1.25,0.65,2.35,rows=3)
    # stoop roof extension on brackets over entry
    s.roof_shed_v(-1.7,1.3,-2.0,-0.6,2.62,2.95,over=0.2)
    s.brackets(((-1.7,-1.95),(1.3,-1.95)),2.62,n=5)
    s.steps(front,0.5,w=2.0,top=0.3,n=2)
    # exposed rafter tails under flared eaves
    s.brackets(front,2.5,n=17); s.brackets(rear,2.5,n=17)
    s.brackets(wingfront,2.35,n=8)
    # rear lanai: shed roof on posts
    s.roof_shed_v(-5.5,5.0,8.2,10.3,2.75,2.35,over=0.25)
    for u in (-5.2,-1.8,1.6,4.8): s.column(u,10.1,0,2.4,r=0.11,mat="trim")
    s.rail(((-5.5,10.25),(5.0,10.25)),0.15,0.95,n=16)
    # board-and-batten walls, all elevations
    s.band(-6.2,5.8,-0.6,8.2,0,0.4,mat="accent",off=0.07)
    u=-5.9
    while u<5.7:
        s.box(u-0.055,u+0.055,-0.72,-0.52,0,EAVE,"trim")
        s.box(u-0.055,u+0.055,8.12,8.32,0,EAVE,"trim")
        u+=0.62
    v=0.0
    while v<8.1:
        s.box(-6.32,-6.12,v-0.055,v+0.055,0,EAVE,"trim")
        s.box(5.72,5.92,v-0.055,v+0.055,0,EAVE,"trim")
        v+=0.62
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 2.9 m / total 5.6 m; see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; see README"}))
