#!/usr/bin/env python3
"""Walker, H. Alexander, Residence (73000665). Evidence: 1905 two-story wood-frame Classical Revival: clapboard ground floor, wood-shingle second floor, hip roof with soffited eaves/scroll brackets, hip-roofed porte-cochere on square fluted columns, covered entry porch, two-story partial-octagon projection with shuttered double-hung windows, large two-floor covered lanai with turned balustrade. Photos viewed (interiors, gardens, formal gardens/front+main entry, rear view, Japanese garden).
Local frame u at 44 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path
REF = "73000665"; NAME = 'Walker, H. Alexander, Residence'
GERS = "1a62718f-631a-4b96-a519-974367b08796"
FOOTPRINTS=[
 {'gersId': '1a62718f-631a-4b96-a519-974367b08796', 'version': 4, 'outline': [[-157.845413, 21.3342669], [-157.8454439, 21.3343021], [-157.8455239, 21.3342412], [-157.8454127, 21.3341145], [-157.8453039, 21.3341974], [-157.845365, 21.3342669], [-157.8453801, 21.3342554], [-157.8453993, 21.3342773], [-157.845413, 21.3342669]]},
]
ANG = 44; EAVE = 6.8; TOTAL = 9.1
WALL = [0.88, 0.86, 0.8, 1]; ROOF = [0.36, 0.34, 0.31, 1]
ACCENT = [0.2, 0.24, 0.22, 1]; TEXTURE = "clapboard"
ANCHOR = (-157.845405225, 21.3342402125)
WKB = "01030000000100000009000000a053909f0dbb63c0a3a2fb839255354049a35de00dbb63c0ef7b8ad294553540904f23880ebb63c0cef9ced490553540f043ef9e0dbb63c0909e228788553540cdb5c3ba0cbb63c08268f7f58d553540db85e63a0dbb63c0a3a2fb83925535400e46915a0dbb63c0eb820bc391553540f631d5820dbb63c0914b773293553540a053909f0dbb63c0a3a2fb8392553540"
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
    # Stage 5 fix: lower, less dominant hip with wide soffited eaves and
    # scroll brackets on all sides; clapboard/shingle floor differentiation.
    s.walls(-9,4,-8,7,0,6.8)
    for h in (0.9,1.8,2.7): s.band(-9,4,-8,7,h,h+0.12,"trim",0.05)   # clapboard shadow lines, ground floor
    for h in (3.9,4.7,5.5,6.2): s.band(-9,4,-8,7,h,h+0.16,"roof",0.05)  # wood-shingle courses, 2nd floor
    s.roof_hip(-9,4,-8,7,6.8,9.1,4.5,over=0.85)
    s.cyl(4.5,2,2.6,0,6.8,"wall",8)  # partial-octagon projection
    s.cone(4.5,2,3.1,6.8,8.4,"roof",8)
    front=((4,7),(-9,7)); side=((4,-8),(4,7)); back=((-9,-8),(4,-8)); west=((-9,7),(-9,-8))
    s.win(front,0.5,1.3,0,2.7,"door")
    for t in (0.18,0.82):
        s.win(front,t,1.3,1.2,3.0); s.win(front,t,1.3,4.2,6.2)
    for t in (0.25,0.55,0.85):
        s.win(side,t,1.2,1.2,3.0); s.win(side,t,1.2,4.2,6.2)
        s.win(back,t,1.2,1.2,3.0); s.win(back,t,1.2,4.2,6.2)
        s.win(west,t,1.2,4.2,6.2)
    # shuttered double-hung windows on the octagon faces
    for seg in (((6.9,0.2),(6.9,3.8)),((5.2,4.3),(3.8,4.3)),((6.6,3.9),(5.4,4.5))):
        s.win(seg,0.5,1.1,1.3,3.0); s.win(seg,0.5,1.1,4.3,6.1)
    for u,v in ((7.05,0.9),(7.05,3.1)):
        s.box(u-0.08,u+0.08,v-0.35,v+0.35,1.3,3.0,"accent"); s.box(u-0.08,u+0.08,v-0.35,v+0.35,4.3,6.1,"accent")
    # two-floor lanai: french doors, thick fluted columns, turned balustrade
    for t in (0.72,0.88): s.win(front,t,1.5,0.2,3.1,"door"); s.win(front,t,1.5,3.8,6.4,"door")
    s.box(-9,-3,7,9.4,0,0.4,"trim"); s.box(-9,-3,7,9.4,3.4,3.7,"trim")
    for u in (-8.6,-6,-3.4):
        s.box(u-0.16,u+0.16,8.85,9.17,0.4,3.4,"trim"); s.box(u-0.16,u+0.16,8.85,9.17,3.7,6.6,"trim")
    s.rail(((-9,9.4),(-3,9.4)),0.4,1.35,22); s.rail(((-9,9.4),(-3,9.4)),3.7,4.65,22)
    s.roof_hip(-9.3,-2.7,6.8,9.7,6.6,7.5,2,over=0.4)
    # covered entry porch, separate from porte-cochere
    s.box(-3.4,0.4,7,8.6,0,0.35,"trim")
    for u in (-3.0,0.0): s.box(u-0.15,u+0.15,8.2,8.5,0.35,3.3,"trim")
    s.roof_hip(-3.7,0.7,6.8,8.9,3.3,4.2,1.6,over=0.35)
    # porte-cochere on square fluted columns
    s.box(1,6.4,7,10.2,0,0.3,"trim")
    for u in (1.4,5.9): s.box(u-0.2,u+0.2,9.55,9.95,0.3,3.4,"trim")
    s.roof_hip(0.7,6.7,6.8,10.5,3.4,4.5,2,over=0.4)
    s.band(-9,4,-8,7,3.25,3.55,"trim",0.10)  # moulded overhang between floors
    s.band(-9,4,-8,7,6.35,6.8,"trim",0.12)
    for seg,n in ((front,12),(back,12),(side,12),(west,12)): s.brackets(seg,6.8,n)
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 6.8 m / total 9.8 m; see README.")
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; see README"}))
