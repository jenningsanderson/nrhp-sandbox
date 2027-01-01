#!/usr/bin/env python3
"""Humboldt County Court House (03000823). 1938-39 PWA Moderne, 3 storeys approx 44 ft, rectangular 105x66 ft, gray brick + Bedford limestone, Mankato/Kasota entrance surround, south front 9 bays with 5 centre bays two-storey courtroom windows, raised basement, wide stone watertable, stone panels/lintels/sills, cast-bronze lettering, 3-band stone cornice, centred entrance with stepped surround, carved eagle keystone, granite steps between stone balustrades, sides 6 bays, rear centre entrance + 5 bays each side. Photos: flat parapet, no tower/cupola/statue.
Match: REASSIGNED in nearby extract: index top 6ac7b7e1 (167 m2, 17x12 m) is far too small for documented 32x20 m courthouse and sits in Humboldt; chosen 2977b826 at Dakota City Main St (USGS/Wikipedia locality), 41x20 m - depth exact, length ML-overmerged, hence too-big. Address/size/axis converge; NRHP point displaced ~900 m west.
u east, v north. Anchor = footprint ring vertex-mean, unverified.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': '2977b826-ca39-41e5-9009-f5912b7d3b7a', 'version': 4, 'outline': [[-94.205333, 42.721908], [-94.205328, 42.721725], [-94.204829, 42.721732], [-94.204834, 42.721915], [-94.205333, 42.721908]]},
]
import math, sys
from pathlib import Path
REF = "03000823"; NAME = 'Humboldt County Court House'
GERS = "2977b826-ca39-41e5-9009-f5912b7d3b7a"
ANG = 0; EAVE = 13.4; TOTAL = 13.9
WALL = [0.62, 0.6, 0.56, 1]; ROOF = [0.3, 0.3, 0.31, 1]
ACCENT = [0.16, 0.2, 0.24, 1]; TEXTURE = "brick"
ANCHOR = (-94.205081, 42.72182)
WKB = "0103000000010000000500000088f2052d248d57c0425c397b675c4540ff3c0d18248d57c051da1b7c615c45406f1118eb1b8d57c0043dd4b6615c4540f8c610001c8d57c0f5bef1b5675c454088f2052d248d57c0425c397b675c4540"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,2.4]
install_panelization(Builder,PANEL)
PTS = footprint_from_wkb(WKB, *ANCHOR)
_T0, _th = uv_transform(ANG)
def T(u, v): return _T0(u, v)
def _sculptor():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4)
    s.B.c = s.T(0, 0)
    return s
def massing(s):
    # Stage-5: documented 105x66 ft = 32.0x20.1 m, centred within the
    # 40.8 m too-big footprint (length trimmed, depth exact).
    s.walls(-16.0,16.0,-10.0,10.0,0,EAVE)
    s.box(-16.0,16.0,-10.0,10.0,EAVE-0.2,EAVE,"roof")

def openings(s):
    S=((-16.0,-10.0),(16.0,-10.0)); N=((16.0,10.0),(-16.0,10.0)); W=((-16.0,10.0),(-16.0,-10.0)); E=((16.0,-10.0),(16.0,10.0))
    for i in range(9):                               # regular 9-bay south front, 3.2 m rhythm
        u=-12.8+i*3.2; tt=(u+16.0)/32.0
        s.win(S,tt,1.5,0.7,2.5)
        if 2<=i<=6: s.win(S,tt,1.7,4.2,10.6)         # two-storey courtroom windows
        else: s.win(S,tt,1.5,4.2,7.0); s.win(S,tt,1.5,8.2,10.8)
        s.win(S,tt,1.4,11.3,12.7)
    s.win(S,0.5,2.2,1.2,4.4,"door"); s.steps(S,0.5,w=4.2,top=1.2,n=6)
    for seg,flip in ((W,True),(E,False)):            # 6-bay sides
        for i in range(6):
            v=-7.5+i*3.0; tt=((10.0-v) if flip else (v+10.0))/20.0
            s.win(seg,tt,1.4,0.7,2.5); s.win(seg,tt,1.4,4.2,7.0); s.win(seg,tt,1.4,8.2,10.8); s.win(seg,tt,1.3,11.3,12.7)
    for i in range(11):                              # rear: centre entrance + 5 each side
        u=-14.0+i*2.8; tt=(16.0-u)/32.0
        if i==5: continue
        s.win(N,tt,1.4,0.7,2.5); s.win(N,tt,1.4,4.2,7.0); s.win(N,tt,1.4,8.2,10.8)
    s.win(N,0.5,2.0,1.0,3.8,"door"); s.steps(N,0.5,w=3.4,top=1.0,n=5)

def refinement(s):
    s.band(-16.0,16.0,-10.0,10.0,0,2.85,mat="wall",off=0.06)  # basement, toned to wall gray
    s.band(-16.0,16.0,-10.0,10.0,2.85,3.2,off=0.1)            # watertable stone band
    for h in (7.35,11.0): s.band(-16.0,16.0,-10.0,10.0,h,h+0.32,off=0.1)
    s.band(-16.0,16.0,-10.0,10.0,12.85,13.4,off=0.16)         # stone cornice bands
    s.band(-16.0,16.0,-10.0,10.0,EAVE,13.9,mat="wall",off=0.1)  # parapet
    # Articulated stepped limestone entrance surround (recessed, not a pale box)
    s.box(-2.05,-1.55,-10.4,-10.0,1.0,5.3,"trim"); s.box(1.55,2.05,-10.4,-10.0,1.0,5.3,"trim")
    s.box(-2.05,2.05,-10.4,-10.0,4.85,5.3,"trim")
    s.box(-1.55,1.55,-10.55,-10.0,5.3,5.75,"trim")
    s.box(-1.15,1.15,-10.35,-10.0,5.75,6.55,"trim")           # panel above door
    s.box(-0.28,0.28,-10.5,-10.3,5.95,6.4,"accent")           # eagle keystone suggestion
    s.box(-1.8,1.8,-10.42,-10.32,6.7,6.9,"accent")            # cast-bronze lettering band

def build():
    s = _sculptor(); massing(s); openings(s); refinement(s); return s
SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Humboldt County Court House: eave 13.4 m, total 13.9 m; held pending re-judge (stage-5 fix); footprint_problem too-big.')
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held-pending-rejudge"}))
