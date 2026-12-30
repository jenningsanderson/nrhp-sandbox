#!/usr/bin/env python3
"""Bespoke rebuild: Wassweiler Hotel (78001688), W of Helena on U.S. 12.
Evidence: one-story red brick hotel on fieldstone foundation, steep gable
roof, L-shaped older part + lower gabled east addition + shed-roof west
addition, wood porch across south front, segmental-arched double-hung
windows with carved caps, four brick chimneys, no north windows except
basement door. Separate rubble-stone bathhouse (contributing #2) is NOT
in this footprint — excluded, flagged. Frame u NE along SE front."""
import json, math, struct, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
REPO = next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(REPO/"pipeline")); sys.path.insert(0, str(REPO/"pipeline/manual"))
from sculpt_lib import Frame, install_panelization, ModelSpec, write_model, run_frame_stages
import footprints
FOOTPRINTS=[
 {'gersId':'d481ed87-bdd0-4141-a96f-bf9ebb712785','version':1,
  'outline':[[-112.106124,46.597418],[-112.106024,46.597342],[-112.105887,46.597427],[-112.105984,46.597501],[-112.105944,46.597526],[-112.105996,46.597566],[-112.106091,46.597507],[-112.106041,46.597469],[-112.106124,46.597418]]},
]
footprints.use(FOOTPRINTS)
import build_nrhp_models as bm
from manual_lib import Builder, plain_texture, P
from render_gltf_png import render
REF, GERS, NAME = "78001688", "d481ed87-bdd0-4141-a96f-bf9ebb712785", "Wassweiler Hotel and Bath Houses"
WALL, ROOF, ACCENT, TEXTURE = [0.58, 0.28, 0.2, 1], [0.3, 0.26, 0.24, 1], [0.2, 0.22, 0.26, 1], "brick"
EAVE, TOTAL = 3.4, 6.75
NOTE = "Eave 3.4m/ridge 6.75m from index; one-story brick hotel proportions from 1978 photos."
ANCHOR = (-112.10602388888888, 46.597463777777776)  # verified sculpt origin, county index.yaml anchor

def footprint_pts():
    # county index.yaml anchor record; ring embedded
    # 2026-12-29 from .cache-nrhp-match/overture-montana.json (this GERS), local m
    # about ANCHOR. B.pts is unused and B.c is overwritten in build(), so the
    # explicit bespoke geometry below is unchanged by this substitution.
    return [
    [-7.658, -5.06], [-0.008, -13.461], [10.471, -4.065], [3.051, 4.115],
    [6.111, 6.878], [2.133, 11.3], [-5.133, 4.778], [-1.309, 0.577],
    ]


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, NOTE, photo_credit='NRHP nomination (see README.md)')
def write_candidate(B, slug, stage=3):
    return write_model(SPEC, B.g, HERE, slug, stage=stage,
                       texture_from_stage=5, wall_color_from_stage=5,
                       extras={"nrhpRef": REF, "gersId": GERS, "anchorLonLat": list(ANCHOR),
        "anchorMethod": "verified sculpt origin (footprint-ring vertex mean), county index.yaml anchor",
        "heightNote": NOTE,
        "inference": "Bespoke manual sculpt from nomination evidence (README.md); "
                     "no photo textures; unseen elevations inferred and labelled.", **({"stage": 5} if stage >= 5 else {})})

def main():
    run_frame_stages(REF, NAME, HERE, (1, 2, 3, 5), 5, build,
                     write_candidate, render)

FR = Frame(1.4, -8.8, 41.8)
EAVE_H, RIDGE = 3.4, 6.75

def build(stage):
    B = Builder(footprint_pts()); B.c = FR.T(0, 5)
    # stage 1: main block + east gabled wing + west shed addition
    FR.walls(B, -4.5, 5.5, 0, 11, EAVE_H)
    FR.gable(B, -4.5, 5.5, 0, 11, EAVE_H, RIDGE, axis="u")
    FR.walls(B, 5.5, 9.5, 0, 8, 3.0)
    FR.gable(B, 5.5, 9.5, 0, 8, 3.0, 5.5, axis="v")
    FR.walls(B, -8.5, -4.5, 0, 9, 2.9)
    FR.shed(B, -8.5, -4.5, -0.2, 9.2, 3.6, 2.9)
    if stage >= 2:
        FR.slab(B, -6.5, 8.5, -2.0, 0, 0, 0.4, "trim")         # porch floor
        FR.shed(B, -6.7, 8.7, -2.2, 0.15, 2.75, 3.35)          # porch roof
        for u in (-6.2, -3.4, -0.6, 2.2, 5.0, 8.2):
            FR.col(B, u, -1.8, 0.4, 2.8, 0.11)
        s = FR.seg(-8.5, 0, 9.5, 0)                            # south front
        B.door(s[0], s[1], 0.52, 1.05, 0.4, 2.55)
        for t in (0.10, 0.26, 0.38, 0.66, 0.80, 0.93):
            B.arch(s[0], s[1], t, 0.9, 1.05, 2.65)
        e = FR.seg(9.5, 0, 9.5, 8)
        B.arch(e[0], e[1], 0.4, 0.9, 1.05, 2.6); B.rect(e[0], e[1], 0.5, 0.7, 3.6, 4.7)
        w = FR.seg(-8.5, 9, -8.5, 0)
        B.arch(w[0], w[1], 0.5, 0.9, 1.0, 2.5)
        n = FR.seg(5.5, 11, -4.5, 11)                          # north: basement door only
        B.door(n[0], n[1], 0.5, 0.95, 0.05, 2.1, transom=False)
        for u, v in ((-3.2, 5.5), (0.6, 5.5), (4.2, 5.5), (7.5, 4.0)):  # four chimneys
            FR.chimney(B, u, v, RIDGE-1.6, RIDGE+0.75, 0.7, "wall")
    if stage >= 5:  # ROUND 5 sculptor: red-brick identity (wall baseColorFactor in write_candidate)
        # + native fieldstone foundation band + brick chimneys
        for (u0, u1, v0, v1) in ((-4.5, 5.5, 0, 11), (5.5, 9.5, 0, 8), (-8.5, -4.5, 0, 9)):
            FR.band(B, u0, u1, v0, v1, 0.0, 0.68, "trim", 0.11)   # fieldstone foundation, all parts
            FR.band(B, u0, u1, v0, v1, 0.30, 0.44, "accent", 0.13)  # fieldstone course line
            FR.band(B, u0, u1, v0, v1, 0.68, 0.86, "accent", 0.09)  # brick water table
        for u, v in ((-3.2, 5.5), (0.6, 5.5), (4.2, 5.5), (7.5, 4.0)):  # four BRICK chimneys (wall=red brick)
            FR.box_at(B, u, v, 0.82, 0.82, RIDGE-1.7, RIDGE+0.82, "wall")
            FR.box_at(B, u, v, 1.02, 1.02, RIDGE+0.62, RIDGE+0.88, "trim")
        s5 = FR.seg(-8.5, 0, 9.5, 0)                            # segmental-arch caps read on brick
        for t in (0.10, 0.26, 0.38, 0.66, 0.80, 0.93):
            B.arch(s5[0], s5[1], t, 1.02, 1.02, 2.72)
        for h in (1.45, 2.35):                                  # brick belt courses S
            B.strip(s5[0], s5[1], h, h+0.13, "trim", 0.07)
    if stage >= 3:
        FR.band(B, -4.5, 5.5, 0, 11, 0, 0.5, "trim", 0.06)     # fieldstone foundation
        FR.slab(B, -6.5, 8.5, -2.0, -1.82, 0.9, 1.05, "trim")  # porch rail
        s = FR.seg(-8.5, 0, 9.5, 0)
        for t in (0.10, 0.26, 0.38, 0.66, 0.80, 0.93):         # carved window caps
            B.poly(s[0], s[1], t, 1.15, [(-.5, 2.78), (.5, 2.78), (.5, 2.95), (-.5, 2.95)], "trim", 0.10)
    return B

if __name__ == '__main__':
    main()
