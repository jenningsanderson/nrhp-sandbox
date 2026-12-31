#!/usr/bin/env python3
"""Washington Place (73000666). Evidence: 1844-47 two-and-half-story coral-stone/wood Greek Revival: almost-square 2-story core, peristyle two-tier verandah (square coral columns below, Tuscan above), symmetrical French doors, central entrance fanlight/sidelights, hipped shingle roof, porte-cochere 1921-22, eastern Glassed Lanai ell + Open Lanai + pavilion, rear ells. NHL nomination text read; photos viewed (front path, two-tier verandah elevations).
Local frame u at -42 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path
REF = "73000666"; NAME = 'Washington Place'
GERS = "352f7022-cc6e-4bd6-8360-c088934b9706"
FOOTPRINTS=[
 {'gersId': '352f7022-cc6e-4bd6-8360-c088934b9706', 'version': 3, 'outline': [[-157.8567394, 21.3089291], [-157.8569225, 21.308834], [-157.8568901, 21.3087797], [-157.8568579, 21.308726], [-157.8568259, 21.3086724], [-157.8567967, 21.3086875], [-157.8566816, 21.308495], [-157.8565656, 21.3085553], [-157.8566755, 21.3087391], [-157.8565227, 21.3088184], [-157.8565451, 21.3088559], [-157.8565588, 21.3088488], [-157.8565697, 21.308867], [-157.8566209, 21.3088405], [-157.8566548, 21.3088972], [-157.8567048, 21.3088713], [-157.8567394, 21.3089291]]},
]
ANG = -42; EAVE = 7.6; TOTAL = 11.6
WALL = [0.94, 0.92, 0.86, 1]; ROOF = [0.45, 0.43, 0.4, 1]
ACCENT = [0.22, 0.26, 0.24, 1]; TEXTURE = "clapboard"
ANCHOR = (-157.85669575, 21.308776075)
WKB = "010300000001000000110000003b06bf686abb63c060483dfa154f35409c16bce86bbb63c093e4b9be0f4f35408478c9a46bbb63c02f2bb92f0c4f3540373a42616bbb63c0c66cc9aa084f3540b45b261e6bbb63c0862d8727054f354043bae9e06abb63c01b2fdd24064f3540b8e287ef69bb63c0c2fa3f87f94e35401edc42fc68bb63c0e981ea7afd4e35401af9bce269bb63c0197f9186094f354003194ba268bb63c02e6700b90e4f3540920145d168bb63c039ad252e114f35403b2300ee68bb63c0aa6807b7104f3540d307dc0469bb63c04ad05fe8114f35403ed23b7069bb63c0272ec72b104f3540c4be53b769bb63c073d30be3134f3540704a2f206abb63c04a2c8430124f35403b06bf686abb63c060483dfa154f3540"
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
    # Stage 5 fix: nearer-square core wrapped by a deep two-tier peristyle
    # verandah (south+east+west), glassed lanai window-wall, pavilion 6/6.
    s.walls(-13,3,-12,6,0,7.6); s.roof_hip(-13,3,-12,6,7.6,11.6,6.5,over=0.7)  # core + steep hip
    for h in (1.1,2.2): s.band(-13,3,-12,6,h,h+0.14,"accent",0.04)  # coral-stone coursing, lower
    for h in (4.6,5.6,6.6): s.band(-13,3,-12,6,h,h+0.10,"trim",0.04)  # ship-lap lines, upper
    s.walls(5.6,20,-12,4,0,4.2); s.box(5.6,20,-12,4,4.2,4.5,"trim")      # glassed/open lanai ell
    s.walls(8,18,-9,1,4.5,7.0); s.roof_hip(8,18,-9,1,7.0,8.8,4,over=0.5)  # pavilion
    s.walls(-8,8,8,16,0,6.4); s.roof_hip(-8,8,8,16,6.4,8.9,5,over=0.5)    # rear ell
    front=((-13,-12),(3,-12)); west=((-13,6),(-13,-12)); east=((3,-12),(3,6))
    s.win(front,0.5,1.9,0.6,3.4,"door")
    s.win(front,0.5,1.7,3.45,4.15,"disc",mat="trim")  # fanlight
    for t in (0.41,0.59): s.win(front,t,0.55,0.7,3.3)  # sidelights
    for t in (0.14,0.30,0.70,0.86):
        s.win(front,t,1.5,0.7,3.4,"door"); s.win(front,t,1.4,4.4,7.0,"door")
    for seg in (west,east):
        for t in (0.22,0.5,0.78):
            s.win(seg,t,1.4,0.7,3.4,"door"); s.win(seg,t,1.4,4.4,7.0,"door")
    # Glassed Lanai: multi-pane triple-hung window-wall (regular narrow panes)
    ell=((5.6,-12),(20,-12)); ell_e=((20,-12),(20,4))
    for i in range(9): s.win(ell,(i+0.5)/9,1.25,0.7,3.9)
    for i in range(6): s.win(ell_e,(i+0.5)/6,1.6,0.7,3.9)
    for u in [5.6+i*1.6 for i in range(10)]: s.box(u-0.07,u+0.07,-12.18,-11.9,0.5,4.1,"trim")
    # pavilion six-over-six windows, both levels, regular rhythm
    pav=((8,-9),(18,-9)); pav_e=((18,-9),(18,1))
    for i in range(5):
        s.win(pav,(i+0.5)/5,1.15,4.9,6.7); s.win(pav_e,(i+0.5)/5,1.0,4.9,6.7)
    # two-tier peristyle verandah wrapping south, west and east of core
    def verandah(u0,u1,v0,v1):
        s.box(u0,u1,v0,v1,0,0.6,"trim"); s.box(u0,u1,v0,v1,3.9,4.15,"trim")
        s.box(u0,u1,v0,v1,7.15,7.45,"trim")
    verandah(-15.6,5.6,-14.6,-12); verandah(-15.6,-13,-14.6,8.6); verandah(3,5.6,-14.6,8.6)
    for u in range(-15,6,3):  # south: square coral below, Tuscan above
        s.box(u,u+0.6,-14.45,-13.85,0.6,3.9,"trim"); s.column(u+0.3,-14.15,4.15,7.15,0.22,"trim")
    for v in range(-13,9,3):
        s.box(-15.45,-14.85,v,v+0.6,0.6,3.9,"trim"); s.column(-15.15,v+0.3,4.15,7.15,0.22,"trim")
        s.box(4.85,5.45,v,v+0.6,0.6,3.9,"trim"); s.column(5.15,v+0.3,4.15,7.15,0.22,"trim")
    s.rail(((-15.6,-14.6),(5.6,-14.6)),4.15,5.05,30)
    s.rail(((-15.6,8.6),(-15.6,-14.6)),4.15,5.05,30)
    s.rail(((5.6,-14.6),(5.6,8.6)),4.15,5.05,30)
    s.box(-8,0,-18.6,-14.6,0,0.5,"trim")  # porte-cochere
    for u in (-7.4,-0.6): s.box(u-0.28,u+0.28,-18.3,-17.75,0.5,3.7,"trim")
    s.roof_hip(-8.5,0.5,-19.1,-14.2,3.7,5.0,3,over=0.5)
    s.steps(((-8,-14.6),(0,-14.6)),0.5,w=4,top=0.6,n=3)  # granite steps
    s.band(-13,3,-12,6,3.7,4.0,"trim",0.09); s.band(-13,3,-12,6,7.15,7.6,"trim",0.12)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 7.6 m / total 11.2 m; see README.")
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; see README"}))
