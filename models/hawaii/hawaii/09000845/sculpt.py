#!/usr/bin/env python3
"""Pua Akala Cabin (09000845). Evidence: NPS Text/Photos NOT DIGITIZED (both 1,965-byte placeholder PNGs). Substitute: USFWS 2021 PWS description - 1883 single-story box-frame side-gable cabin, koa plank construction, wood-shingle exterior cladding, corrugated-metal roof, wood-post foundation, wood multi-light single-hung sash (some sliding), front entry under inset porch roof, rear enclosed porch, original portion 35x27 ft plus kitchen wing/bathroom 1930-50.
Local frame u at 81 deg from east. Sculpt origin = footprint ring
vertex-mean anchor. No arguments; writes candidate.gltf beside itself.
No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "09000845"; NAME = "Pua Akala Cabin"
GERS = "236b8df9-fdbc-4085-9349-2d6110ff9625"
FOOTPRINTS=[
 {'gersId': '236b8df9-fdbc-4085-9349-2d6110ff9625', 'version': 4, 'outline': [[-155.33179, 19.787237], [-155.331854, 19.787247], [-155.331868, 19.787162], [-155.331805, 19.787153], [-155.33179, 19.787237]]},
]
ANG = 81; EAVE = 2.9; TOTAL = 4.6
WALL = [0.42, 0.3, 0.2, 1]; ROOF = [0.5, 0.52, 0.5, 1]
ACCENT = [0.2, 0.16, 0.12, 1]
# Wood-shingle cladding per USFWS description (stage-5 judge fix): the
# shared library has no shingle pattern; its staggered-course "stone"
# pattern is the closest shingle-course approximation, not clapboard.
TEXTURE = "stone"
ANCHOR = (-155.33182925, 19.78719975)
WKB = "010300000001000000050000007ae40f069e6a63c07f33315d88c933407fa1478c9e6a63c0c6dff60489c93340d8d2a3a99e6a63c069a7e67283c93340c7f484259e6a63c0c3f2e7db82c933407ae40f069e6a63c07f33315d88c93340"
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
    # Massing / roof

    # Raised on wood-post foundation (posts below), floor at 0.35 m.
    s.walls(-4.7,4.7,-3.4,3.4,0.35,EAVE)
    s.box(-4.7,4.7,-3.4,3.4,0.22,0.35,"trim")    # floor slab
    s.roof_gable(-4.7,4.7,-3.4,3.4,EAVE,TOTAL,axis="u",over=0.4)
    s.box(-2.2,2.2,-4.5,-3.4,0.2,0.35,"trim")   # inset-porch deck (front)
    # Porch roof tucked under the main eave (was intersecting it).
    s.roof_shed_v(-2.4,2.4,-4.6,-3.4,2.45,2.78,over=0.1)
    s.box(-1.6,1.6,3.4,4.3,0.35,2.5,"wall")      # rear enclosed porch
    s.roof_shed_v(-1.8,1.8,3.4,4.45,2.72,2.5,over=0.08)

    # Openings / features

    front=((-4.7,-3.4),(4.7,-3.4)); rear=((4.7,3.4),(-4.7,3.4))
    s.win(front,0.5,1.0,0.35,2.4,"door")
    s.win(front,0.22,0.95,1.0,2.35); s.win(front,0.78,0.95,1.0,2.35)  # porch windows
    for t in (0.2,0.5,0.8):
        s.win(rear,t,0.95,1.0,2.35)
    for seg in (((4.7,-3.4),(4.7,3.4)),((-4.7,3.4),(-4.7,-3.4))):
        s.win(seg,0.32,0.9,1.0,2.35); s.win(seg,0.68,0.9,1.0,2.35)

    # Materials / refinement

    for u in (-2.1,2.1):
        s.column(u,-4.4,0.35,2.45,r=0.09,mat="trim")
    # Discrete wood foundation posts, open beneath (was a solid skirt).
    for u in (-4.45,-2.2,0.0,2.2,4.45):
        s.box(u-0.11,u+0.11,-3.51,-3.29,0,0.35,"accent")
        s.box(u-0.11,u+0.11,3.29,3.51,0,0.35,"accent")
    for v in (-1.7,0.0,1.7):
        s.box(-4.81,-4.59,v-0.11,v+0.11,0,0.35,"accent")
        s.box(4.59,4.81,v-0.11,v+0.11,0,0.35,"accent")
    # Multi-light sash expressed (stage-5 judge fix): USFWS PWS documents
    # front windows A-C as 6/6 single-hung. Muntin bars (2 vertical,
    # 3 horizontal incl. meeting rail) over every modelled window.
    for u in (-2.63,2.63):                       # front windows
        for du in (-0.16,0.16):
            s.box(u+du-0.03,u+du+0.03,-3.54,-3.4,1.0,2.35,"trim")
        for h in (1.34,1.68,2.01):
            s.box(u-0.47,u+0.47,-3.54,-3.4,h-0.03,h+0.03,"trim")
    for u in (-2.82,0.0,2.82):                   # rear windows
        for du in (-0.16,0.16):
            s.box(u+du-0.03,u+du+0.03,3.4,3.54,1.0,2.35,"trim")
        for h in (1.34,1.68,2.01):
            s.box(u-0.47,u+0.47,3.4,3.54,h-0.03,h+0.03,"trim")
    for v in (-1.22,1.22):                       # end windows, both ends
        for sgn in (-1,1):
            u0,u1=(4.7,4.84) if sgn>0 else (-4.84,-4.7)
            for dv in (-0.15,0.15):
                s.box(u0,u1,v+dv-0.03,v+dv+0.03,1.0,2.35,"trim")
            for h in (1.34,1.68,2.01):
                s.box(u0,u1,v-0.45,v+0.45,h-0.03,h+0.03,"trim")
    s.steps(((-2.2,-4.5),(2.2,-4.5)),0.5,w=1.6,top=0.35,n=2)

    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 2.9 m / total 4.6 m; see README.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": "pending independent judge; see README"}))
