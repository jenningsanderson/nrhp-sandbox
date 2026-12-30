#!/usr/bin/env python3
"""Bespoke rebuild: Fisk House (06001248), 319 N. Rodney St., Helena.
TEXT-ONLY: Photos PDF is the NPS not-yet-digitized placeholder; sculpted
from Section 7 evidence in the county index + old docstring. Late
Victorian: two-story + attic, wood frame, stone foundation, clapboard
with decorative shingle band between floors, hipped roof with protruding
gabled bays W/S/E, west entry porch on four round columns, 8ft carved
door + sidelights, 9x3ft bay window north of porch, curved turret-like
south bay, north wrap porch to east rear, two-story hipped kitchen wing
east, two brick chimneys. Frame: u east/rear, v north, rotated -30deg."""
import json, math, struct, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
REPO = next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(REPO/"pipeline")); sys.path.insert(0, str(REPO/"pipeline/manual"))
from sculpt_lib import Frame, install_panelization, ModelSpec, write_model, run_frame_stages
import footprints
FOOTPRINTS=[
 {'gersId':'bb0ba44d-3e99-4917-aba3-054748655028','version':2,
  'outline':[[-112.0329254,46.5874612],[-112.0329809,46.5874833],[-112.0330206,46.5874419],[-112.0329984,46.5874331],[-112.0330107,46.5874143],[-112.0330358,46.5874203],[-112.0330544,46.5874179],[-112.0330708,46.587399],[-112.0330644,46.587387],[-112.0329301,46.5873328],[-112.0328986,46.5873705],[-112.0328595,46.5873549],[-112.0328565,46.5873593],[-112.0328384,46.5873529],[-112.0327941,46.587407],[-112.0328875,46.5874472],[-112.0328875,46.5874564],[-112.032912,46.5874652],[-112.0329254,46.5874612]]},
]
footprints.use(FOOTPRINTS)
import build_nrhp_models as bm
from manual_lib import Builder, plain_texture, P
from render_gltf_png import render
REF, GERS, NAME = "06001248", "bb0ba44d-3e99-4917-aba3-054748655028", "Fisk, Robert and Elizabeth, House"
WALL, ROOF, ACCENT, TEXTURE = [0.9, 0.85, 0.72, 1], [0.3, 0.26, 0.22, 1], [0.2, 0.22, 0.26, 1], "clapboard"
EAVE, TOTAL = 6.6, 9.6
NOTE = "TEXT-ONLY (Photos PDF not digitized). Eave 6.6m/ridge 9.6m inferred from two stories + attic; Overture ML height 4.12m set aside."
ANCHOR = (-112.03294478947369, 46.58741396842105)  # verified sculpt origin, county index.yaml anchor

def footprint_pts():
    # county index.yaml anchor record; ring embedded
    # 2026-12-29 from .cache-nrhp-match/overture-montana.json (this GERS), local m
    # about ANCHOR. B.pts is unused and B.c is overwritten in build(), so the
    # explicit bespoke geometry below is unchanged by this substitution.
    return [
    [1.483, 5.221], [-2.763, 7.664], [-5.8, 3.088], [-4.101, 2.115],
    [-5.042, 0.037], [-6.963, 0.7], [-8.386, 0.435], [-9.64, -1.655],
    [-9.151, -2.981], [1.124, -8.972], [3.534, -4.805], [6.525, -6.529],
    [6.755, -6.043], [8.139, -6.751], [11.528, -0.77], [4.383, 3.673],
    [4.383, 4.69], [2.509, 5.663],
    ]


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, NOTE, photo_credit='NRHP nomination (see README.md)')
def write_candidate(B, slug, stage=3):
    return write_model(SPEC, B.g, HERE, slug, stage=stage, extras={
        "nrhpRef": REF, "gersId": GERS, "anchorLonLat": list(ANCHOR),
        "anchorMethod": "verified sculpt origin (footprint-ring vertex mean), county index.yaml anchor",
        "heightNote": NOTE,
        "inference": "Bespoke manual sculpt from nomination evidence (README.md); "
                     "no photo textures; unseen elevations inferred and labelled."})

def main():
    run_frame_stages(REF, NAME, HERE, (1, 2, 3), 3, build,
                     write_candidate, render)

FR = Frame(0.5, -0.5, -30.0)
EAVE_H, RIDGE = 6.6, 9.6

def porch(B, u0, u1, v0, v1, roof_h, cols):
    FR.slab(B, u0, u1, v0, v1, 0.0, 0.45, "trim")            # porch floor
    FR.slab(B, u0-0.15, u1+0.15, v0-0.15, v1+0.15, roof_h, roof_h+0.28, "roof")
    for u, v in cols: FR.col(B, u, v, 0.45, roof_h, 0.13)

def build(stage):
    B = Builder(footprint_pts()); B.c = FR.T(1.5, 0)
    # stage 1: massing — main block, kitchen wing, south turret bay, gabled bays
    FR.walls(B, -5, 5, -5, 5, EAVE_H); FR.hip(B, -5, 5, -5, 5, EAVE_H, RIDGE, 3.4)
    FR.walls(B, 5, 9.5, -3.2, 3.2, 5.7); FR.hip(B, 5, 9.5, -3.2, 3.2, 5.7, 8.1, 2.6)
    x, y = FR.T(-0.5, -5.1)                                   # curved south bay
    B.g.cylinder("wall", [x, 0, -y], 1.95, EAVE_H, segments=18)
    B.g.cone("roof", [x, EAVE_H, -y], 2.25, 2.5, segments=18)
    FR.slab(B, -6.3, -5, -0.6, 2.6, 0, EAVE_H, "wall")        # west gabled bay
    FR.gable(B, -6.3, -4.2, -0.6, 2.6, EAVE_H, 8.7, axis="u")
    FR.slab(B, 1.2, 4.2, 5, 6.1, 0, EAVE_H, "wall")           # north gabled bay
    FR.gable(B, 1.2, 4.2, 4.2, 6.1, EAVE_H, 8.5, axis="v")
    if stage >= 2:
        porch(B, -7.6, -5, -4.6, -0.8, 3.35,
              [(-7.35, -4.35), (-7.35, -2.7), (-7.35, -1.05), (-6.1, -4.35)])  # 4 round cols
        w = FR.seg(-5, -4.6, -5, -0.8)
        B.door(w[0], w[1], 0.5, 1.15, 0.45, 2.9, transom=True)   # 8ft carved door
        B.rect(w[0], w[1], 0.24, 0.42, 1.2, 2.9); B.rect(w[0], w[1], 0.76, 0.42, 1.2, 2.9)
        FR.slab(B, -6.05, -5, 2.9, 5.0, 0.45, 3.1, "wall")       # 9x3ft bay window block
        bw = FR.seg(-6.05, 2.9, -6.05, 5.0)
        B.rect(bw[0], bw[1], 0.5, 1.5, 1.05, 2.75, mullions=2)
        B.rect(bw[0], bw[1], 0.14, 0.6, 1.05, 2.75); B.rect(bw[0], bw[1], 0.86, 0.6, 1.05, 2.75)
        porch(B, -5, 9.5, 5.0, 6.9, 3.3,                          # north wrap porch
              [(-4.6, 6.65), (-1.5, 6.65), (1.6, 6.65), (4.6, 6.65), (7.6, 6.65), (9.2, 6.65)])
        n = FR.seg(-5, 5, 5, 5)
        for t in (0.16, 0.38, 0.62, 0.86):
            B.rect(n[0], n[1], t, 0.95, 1.15, 2.75); B.rect(n[0], n[1], t, 0.95, 4.15, 5.75)
        s = FR.seg(5, -5, -5, -5)
        for t in (0.18, 0.82):
            B.rect(s[0], s[1], t, 0.95, 1.15, 2.75); B.rect(s[0], s[1], t, 0.95, 4.15, 5.75)
        e = FR.seg(9.5, -3.2, 9.5, 3.2)                           # kitchen wing east
        B.door(e[0], e[1], 0.5, 1.0, 0.1, 2.4)
        B.rect(e[0], e[1], 0.2, 0.85, 1.2, 2.6); B.rect(e[0], e[1], 0.8, 0.85, 1.2, 2.6)
        B.rect(e[0], e[1], 0.35, 0.85, 3.9, 5.2); B.rect(e[0], e[1], 0.65, 0.85, 3.9, 5.2)
        FR.chimney(B, 3.4, 4.2, 6.2, 9.9, 0.85)                   # north chimney
        FR.chimney(B, 3.4, -4.2, 6.2, 9.9, 0.85)                  # south chimney
    if stage >= 3:
        FR.band(B, -5, 5, -5, 5, 3.15, 3.75, "roof", 0.07)       # decorative shingle band
        FR.band(B, 5, 9.5, -3.2, 3.2, 3.15, 3.75, "roof", 0.07)
        FR.band(B, -5, 5, -5, 5, 0.0, 0.55, "trim", 0.05)         # stone foundation
        # spindle balustrade hint: rails on west + north porches
        FR.slab(B, -7.6, -7.42, -4.6, -0.8, 0.95, 1.12, "trim")
        FR.slab(B, -5, 9.5, 6.72, 6.9, 0.95, 1.12, "trim")
        for u in (-3.2, 0.2, 3.4):                                # attic dormers, south slope
            FR.slab(B, u-0.55, u+0.55, -4.9, -3.6, 6.55, 7.75, "wall")
            FR.gable(B, u-0.65, u+0.65, -5.0, -3.5, 7.75, 8.45, axis="v", over=0.1)
            d = FR.seg(u-0.55, -4.9, u+0.55, -4.9); B.rect(d[0], d[1], 0.5, 0.65, 6.8, 7.6)
    return B

if __name__ == '__main__':
    main()
