#!/usr/bin/env python3
"""Aloha Tower (76000660). Evidence: 184-foot (56.1 m) ten-story concrete tower, modernistic Gothic: accentuated vertical lines, corner square pylons with vertical slot arched windows, convex pointed hip roofs, higher central roof with widow's walk, dormers, mast with cross-arm, clock faces with ALOHA lettering, white painted exterior, 10th-floor observatory balcony. Photos viewed (tower top/clocks, full tower from Pier 10).
Local frame u at 31 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path
REF = "76000660"; NAME = 'Aloha Tower'
GERS = "ba3a9a47-26fa-4552-b1ff-f272b0062491"
FOOTPRINTS=[
 {'gersId': 'ba3a9a47-26fa-4552-b1ff-f272b0062491', 'version': 1, 'outline': [[-157.8635486, 21.3058087], [-157.8633582, 21.3055139], [-157.8631333, 21.30564], [-157.8633237, 21.3059348], [-157.8635486, 21.3058087]]},
]
ANG = 31; EAVE = 42.0; TOTAL = 56.1
WALL = [0.92, 0.9, 0.84, 1]; ROOF = [0.23, 0.26, 0.24, 1]
ACCENT = [0.16, 0.2, 0.22, 1]; TEXTURE = "stucco"
ANCHOR = (-157.86334095, 21.30572435)
WKB = "010300000001000000050000003670ac30a2bb63c010559d7a494e3540783760a1a0bb63c032f9b028364e3540d5f2b9c99ebb63c075594c6c3e4e3540932b0659a0bb63c053b538be514e35403670ac30a2bb63c010559d7a494e3540"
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
    # Stage 5 fix: convex-profile pointed hips (stacked tiers), dark stucco
    # roofs, ten floors of 3-window bands, large pale clocks, projecting
    # observatory balcony + widow's walk, dormers, taller mast; invented
    # west terminal trapezoid removed (base kept to east/tower portion).
    s.walls(-2,13,-18,18,0,6.0); s.box(-2,13,-18,18,6.0,6.5,"trim")  # terminal base, east portion only
    s.walls(0,13,-7,7,0,42.0)  # tower shaft
    s.walls(1.5,11.5,-5.5,5.5,42.0,48.0)
    def convex_hip(cu,cv,hu,hv,h0,h1):
        # three stacked pyramid tiers with shrinking plan = convex profile
        s.pyramid(cu,cv,hu,hv,h0,h0+(h1-h0)*0.45)
        s.pyramid(cu,cv,hu*0.72,hv*0.72,h0+(h1-h0)*0.38,h0+(h1-h0)*0.78)
        s.pyramid(cu,cv,hu*0.42,hv*0.42,h0+(h1-h0)*0.70,h1)
    convex_hip(6.5,0,5.6,6.1,48.0,56.1)  # central roof, highest
    for du,dv in ((-6,-6.5),(6,-6.5),(-6,6.5),(6,6.5)):
        s.box(6.5+du-1.4,6.5+du+1.4,dv-1.4,dv+1.4,0,46.0,"wall")  # corner pylons
        convex_hip(6.5+du,dv,1.85,1.85,46.0,50.8)
    faces=[((13,-7),(13,7)),((0,7),(0,-7)),((0,7),(13,7)),((13,-7),(0,-7))]
    for seg in faces:
        s.win(seg,0.5,5.6,35.8,41.4,"disc",mat="trim")  # large pale clock face
        for f in range(10):  # ten floors, three windows per face
            h=8.5+f*3.35
            if h>34: continue
            for t in (0.28,0.5,0.72): s.win(seg,t,1.05,h,h+2.3,"arch")
        for t in (0.3,0.5,0.7): s.win(seg,t,1.3,43.0,47.2,"arch")  # observatory
    s.win(faces[0],0.5,3.4,0,5.6,"door")
    base=((13,-18),(13,18))
    for t in [i/8 for i in range(1,8)]: s.win(base,t,2.0,1.2,5.2,"arch")
    # projecting 10th-floor observatory balcony with ALOHA parapet + rail
    s.band(-0.7,13.7,-7.7,7.7,41.7,42.5,"accent",0.12)
    s.box(-0.9,13.9,-7.9,7.9,42.5,42.85,"trim")
    s.rail(((-0.9,-7.9),(13.9,-7.9)),42.85,43.8,20); s.rail(((13.9,7.9),(-0.9,7.9)),42.85,43.8,20)
    s.rail(((-0.9,7.9),(-0.9,-7.9)),42.85,43.8,20); s.rail(((13.9,-7.9),(13.9,7.9)),42.85,43.8,20)
    # dormers on central roof slopes + widow's-walk rail at its base
    for u,v in ((6.5,4.6),(6.5,-4.6),(2.2,0),(10.8,0)):
        s.box(u-0.7,u+0.7,v-0.7,v+0.7,48.6,50.4,"wall"); s.pyramid(u,v,0.95,0.95,50.4,51.6)
    s.rail(((1.2,-5.8),(11.8,-5.8)),48.0,48.9,16); s.rail(((11.8,5.8),(1.2,5.8)),48.0,48.9,16)
    s.column(6.5,0,54.0,59.5,0.13,"accent")  # signal mast
    s.box(4.9,8.1,-0.12,0.12,57.6,57.85,"accent")  # cross-arm
    s.band(0,13,-7,7,7.5,8.1,"trim",0.10); s.band(-2,13,-18,18,5.5,6.0,"trim",0.10)
    for u in (0.4,6.5,12.6):
        s.box(u-0.3,u+0.3,6.8,7.25,8,42,"trim"); s.box(u-0.3,u+0.3,-7.25,-6.8,8,42,"trim")
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 42.0 m / total 56.1 m; see README.")
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; see README"}))
