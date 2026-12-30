#!/usr/bin/env python3
"""Bespoke rebuild: Childs Carriage House (95001263), 318 E. Sixth Ave., Helena.
Evidence (county index + old manual docstring, evidence only): 1.5-story
coursed native-stone barn, rectangular mass, clipped-gable (jerkinhead)
wood-shingle roof, cut-stone quoins SE corner, segmental brick arches +
heavy wooden sills; south facade to Sixth Ave: central carriage entrance
under heavy wooden lintel, gabled dormer centred above, east-offset former
panelled door infilled; east gable end door+window, pair in gable; west
three small first-floor windows, larger centred upper unit. Frame: u NE
along SE long facade (61.8deg, footprint long edge), v NW inward."""
import json, math, struct, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
REPO = next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(REPO/"pipeline")); sys.path.insert(0, str(REPO/"pipeline/manual"))
from sculpt_lib import Frame, install_panelization, ModelSpec, write_model, run_frame_stages
import footprints
FOOTPRINTS=[
 {'gersId':'b51f0a49-6558-4dbf-9bbe-78dd14246cd1','version':2,
  'outline':[[-112.0339009,46.5872345],[-112.0338036,46.5873591],[-112.0339363,46.5874078],[-112.0340407,46.587274],[-112.033969,46.5872412],[-112.0339558,46.5872527],[-112.0339257,46.5872412],[-112.0339009,46.5872345]]},
]
footprints.use(FOOTPRINTS)
import build_nrhp_models as bm
from manual_lib import Builder, plain_texture, P
from render_gltf_png import render
REF, GERS, NAME = "95001263", "b51f0a49-6558-4dbf-9bbe-78dd14246cd1", "Childs Carriage House"
WALL, ROOF, ACCENT, TEXTURE = [0.62, 0.55, 0.45, 1], [0.38, 0.3, 0.22, 1], [0.16, 0.14, 0.12, 1], "stone"
EAVE, TOTAL = 4.3, 7.05
NOTE = "Eave 4.3m/ridge 7.05m: index total 7.05m (Overture height); 1.5-story stone barn proportions from nomination photos."
ANCHOR = (-112.0339291125, 46.587280625)  # verified sculpt origin, county index.yaml anchor

PANEL = [False, 1.6]  # stage 6: panelize large planes (<=1.6 m panels). The
# painter renderer (and any centroid-sorted viewer) mis-sorts single-quad
# walls/roofs, drawing diagonal wedges over openings; panels also read as
# bay rhythm / stone coursing / panel joints in the render.
install_panelization(Builder, PANEL)

def footprint_pts():
    # county index.yaml anchor record; ring embedded
    # 2026-12-29 from .cache-nrhp-match/overture-montana.json (this GERS), local m
    # about ANCHOR. B.pts is unused and B.c is overwritten in build(), so the
    # explicit bespoke geometry below is unchanged by this substitution.
    return [
    [2.158, -5.099], [9.602, 8.675], [-0.55, 14.058], [-8.537, -0.732],
    [-3.052, -4.358], [-2.042, -3.087], [0.261, -4.358],
    ]


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, NOTE, photo_credit='NRHP nomination (see README.md)')
def write_candidate(B, slug, stage=3):
    return write_model(SPEC, B.g, HERE, slug, stage=stage,
                       texture_from_stage=5, wall_color_from_stage=5,
                       extras={"nrhpRef": REF, "gersId": GERS, "anchorLonLat": list(ANCHOR),
        "anchorMethod": "verified sculpt origin (footprint-ring vertex mean), county index.yaml anchor",
        "heightNote": NOTE,
        "inference": "Bespoke manual sculpt from nomination evidence (README.md); "
                     "no photo textures; unseen elevations inferred and labelled.", **({"stage": stage} if stage >= 5 else {})})

def main():
    run_frame_stages(REF, NAME, HERE, (1, 2, 3, 5, 6), 6, build,
                     write_candidate, render, panel=PANEL, panel_stage=6, argv_stages=True)

FR = Frame(5.9, 1.8, 61.8, panel=PANEL)   # origin on SE (south) facade midpoint
U0, U1, V1, EAVE_H, RIDGE = -7.5, 7.5, 10.5, 4.3, 7.05

def clipped_gable(B):
    """Jerkinhead: main slopes + clipped (hipped) gable tops at both ends."""
    vm, clip = V1/2, 1.6
    FR.quad3(B, [(U0, 0, EAVE_H), (U1, 0, EAVE_H), (U1-clip, vm, RIDGE), (U0+clip, vm, RIDGE)])
    FR.quad3(B, [(U1, V1, EAVE_H), (U0, V1, EAVE_H), (U0+clip, vm, RIDGE), (U1-clip, vm, RIDGE)])
    for ue, ur in ((U0, U0+clip), (U1, U1-clip)):  # clipped end slopes + gable walls below
        FR.quad3(B, [(ue, 0, EAVE_H), (ue, V1, EAVE_H), (ur, vm, RIDGE), (ur, vm, RIDGE)])
        FR.tri(B, (ue, 0, EAVE_H), (ue, V1, EAVE_H), (ue, vm, RIDGE-1.15))

def build(stage):
    B = Builder(footprint_pts()); B.c = FR.T(0, V1/2)
    # stage 1: massing
    FR.walls(B, U0, U1, 0, V1, EAVE_H)
    clipped_gable(B)
    if stage >= 2:  # openings/features
        s = FR.seg(U0, 0, U1, 0)                       # south facade
        B.arch(s[0], s[1], 0.50, 3.1, 0.05, 3.15)      # central carriage entrance
        B.strip(s[0], s[1], 3.15, 3.45, "trim", 0.10)  # heavy wooden lintel band (centre reads via arch trim)
        B.arch(s[0], s[1], 0.78, 1.0, 0.75, 2.7)       # east-offset infilled door -> window
        B.arch(s[0], s[1], 0.20, 0.95, 1.15, 2.75)     # west south window
        # gabled dormer centred above entrance, on south slope
        FR.slab(B, -0.75, 0.75, 0.55, 2.3, 3.55, 5.15, "wall")
        FR.gable(B, -0.85, 0.85, 0.45, 2.4, 5.15, 5.95, axis="v", over=0.12)
        d = FR.seg(-0.75, 0.55, 0.75, 0.55); B.rect(d[0], d[1], 0.5, 0.85, 3.85, 4.95)
        e = FR.seg(U1, 0, U1, V1)                      # east gable end
        B.door(e[0], e[1], 0.30, 1.0, 0.05, 2.35, transom=False)
        B.arch(e[0], e[1], 0.68, 0.95, 1.15, 2.75)
        B.rect(e[0], e[1], 0.42, 0.7, 4.45, 5.55); B.rect(e[0], e[1], 0.58, 0.7, 4.45, 5.55)
        w = FR.seg(U0, V1, U0, 0)                      # west gable end
        for t in (0.22, 0.5, 0.78): B.arch(w[0], w[1], t, 0.7, 1.35, 2.55)
        B.rect(w[0], w[1], 0.5, 1.25, 4.35, 5.75)      # larger centred upper unit
        n = FR.seg(U1, V1, U0, V1)                     # rear (inferred fenestration)
        for t in (0.25, 0.5, 0.75): B.arch(n[0], n[1], t, 0.9, 1.15, 2.75)
    if stage >= 5:  # ROUND 5 sculptor: recompose south facade + sharpen clipped gable
        s5 = FR.seg(U0, 0, U1, 0)
        B.strip(s5[0], s5[1], 3.12, 3.48, "wall", 0.13)        # kill full-width lintel band
        B.arch(s5[0], s5[1], 0.50, 3.35, 0.05, 3.20)           # carriage entrance CENTRED under dormer
        B.poly(s5[0], s5[1], 0.50, 3.9, [(-.5, 3.18), (.5, 3.18), (.5, 3.52), (-.5, 3.52)], "trim", 0.16)  # heavy lintel, entrance only
        for t in (0.42, 0.50, 0.58):                           # carriage door leaves
            B.poly(s5[0], s5[1], t, 0.09, [(-.5, 0.08), (.5, 0.08), (.5, 2.95), (-.5, 2.95)], "trim", 0.12)
        B.poly(s5[0], s5[1], 0.78, 1.25, [(-.5, 0.35), (.5, 0.35), (.5, 2.85), (-.5, 2.85)], "wall", 0.10)  # east infilled door panel
        B.arch(s5[0], s5[1], 0.78, 0.85, 1.35, 2.75)           # window in infilled door
        B.arch(s5[0], s5[1], 0.20, 1.0, 1.10, 2.80)            # west window, brick-arch read
        d5 = FR.seg(-0.75, 0.55, 0.75, 0.55)                   # dormer centred on entrance axis
        B.rect(d5[0], d5[1], 0.5, 0.95, 3.80, 5.0, mullions=2)
        FR.slab(B, -0.95, 0.95, 0.40, 0.62, 5.02, 5.28, "trim")  # dormer cap frame
        FR.slab(B, U0+1.35, U1-1.35, V1/2-0.16, V1/2+0.16, RIDGE-0.06, RIDGE+0.14, "trim")  # ridge cap
        for ue, ur in ((U0, U0+1.6), (U1, U1-1.6)):            # clipped-gable end edges, sharpened
            FR.quad3(B, [(ue, 0, EAVE_H), (ue+ (0.28 if ue==U0 else -0.28), 0, EAVE_H),
                         (ur, V1/2, RIDGE), (ur, V1/2, RIDGE)], "trim")
            FR.quad3(B, [(ue, V1, EAVE_H), (ue+ (0.28 if ue==U0 else -0.28), V1, EAVE_H),
                         (ur, V1/2, RIDGE), (ur, V1/2, RIDGE)], "trim")
            FR.tri(B, (ue, 1.2, EAVE_H), (ue, V1-1.2, EAVE_H), (ue, V1/2, RIDGE-1.05), "wall")
        FR.band(B, U0, U1, 0, V1, 0.0, 0.45, "trim", 0.07)     # stone plinth / material separation
    if stage >= 3:  # refinement
        for i in range(6):  # cut-stone quoins, SE corner (u=U1,v=0), alternating
            FR.box_at(B, U1-0.05, 0.05, 0.62 if i % 2 else 0.42, 0.42 if i % 2 else 0.62,
                      i*0.72, i*0.72+0.66, "trim")
        FR.band(B, U0, U1, 0, V1, EAVE_H-0.28, EAVE_H-0.05, "trim", 0.05)  # eave course
        s = FR.seg(U0, 0, U1, 0)
        for t in (0.20, 0.78):  # heavy wooden sills
            B.poly(s[0], s[1], t, 1.25, [(-.5, 0.98), (.5, 0.98), (.5, 1.14), (-.5, 1.14)], "trim", 0.11)
        FR.chimney(B, -4.6, V1/2, RIDGE-0.7, RIDGE+0.55, 0.65, "wall")

    if stage >= 6:  # ROUND 6: panelized planes + coursed stone / brick-arch /
        # shingle-course identity (re-judge: roof broad hip, stone flat tan).
        for k in range(8):  # coursed native stone: horizontal courses, all faces
            h = 0.52+k*0.54
            FR.band(B, U0, U1, 0, V1, h, h+0.09, "trim", 0.045)
        for (cu, cv) in ((U0, 0), (U1, 0), (U0, V1), (U1, V1)):  # quoins, all corners
            for i in range(6):
                FR.box_at(B, cu, cv, 0.66 if i % 2 else 0.44,
                          0.44 if i % 2 else 0.66, i*0.72, i*0.72+0.64, "trim")
        s6 = FR.seg(U0, 0, U1, 0)  # segmental BRICK arches (roof-brown) + dark sash
        B.arch(s6[0], s6[1], 0.50, 3.85, 0.02, 3.42, mat="roof", keystone=True)
        B.arch(s6[0], s6[1], 0.50, 3.35, 0.05, 3.20)
        for t in (0.20, 0.78):
            B.arch(s6[0], s6[1], t, 1.45, 1.02, 3.02, mat="roof", keystone=True)
            B.arch(s6[0], s6[1], t, 1.05, 1.10, 2.82)
        for du in (-1.05, -0.35, 0.35, 1.05):  # carriage-door planks + braces
            B.poly(s6[0], s6[1], 0.5+du/15.0, 0.09,
                   [(-.5, 0.12), (.5, 0.12), (.5, 2.9), (-.5, 2.9)], "trim", 0.14)
        for sgn in (-1, 1):
            FR.quad3(B, [(sgn*1.55, -0.14, 0.25), (sgn*1.38, -0.14, 0.25),
                         (sgn*0.12, -0.14, 2.75), (sgn*0.29, -0.14, 2.75)], "trim")
        for k in range(1, 7):  # wood-shingle courses on both slopes
            t = k/7; v = t*V1/2; h = EAVE_H+t*(RIDGE-EAVE_H)
            FR.quad3(B, [(-5.7, v-0.05, h+0.045), (5.7, v-0.05, h+0.045),
                         (5.7, v+0.13, h+0.13), (-5.7, v+0.13, h+0.13)], "trim")
            FR.quad3(B, [(5.7, V1-v+0.05, h+0.045), (-5.7, V1-v+0.05, h+0.045),
                         (-5.7, V1-v-0.13, h+0.13), (5.7, V1-v-0.13, h+0.13)], "trim")
        for ue, ur in ((U0, U0+1.6), (U1, U1-1.6)):  # clipped-gable hip rafters, bold
            for vv in (0, V1):
                FR.quad3(B, [(ue, vv, EAVE_H), (ue+(0.34 if ue == U0 else -0.34), vv, EAVE_H),
                             (ur, V1/2, RIDGE+0.05), (ur, V1/2, RIDGE+0.05)], "trim")
        e6 = FR.seg(U1, 0, U1, V1)  # east gable end, re-read at scale
        B.arch(e6[0], e6[1], 0.68, 1.4, 1.05, 2.95, mat="roof", keystone=True)
        B.arch(e6[0], e6[1], 0.68, 1.0, 1.15, 2.75)
        B.rect(e6[0], e6[1], 0.40, 0.85, 4.4, 5.65, mullions=2)
        B.rect(e6[0], e6[1], 0.60, 0.85, 4.4, 5.65, mullions=2)
        w6 = FR.seg(U0, V1, U0, 0)  # west gable end
        for t in (0.22, 0.5, 0.78):
            B.arch(w6[0], w6[1], t, 1.05, 1.28, 2.72, mat="roof")
            B.arch(w6[0], w6[1], t, 0.72, 1.35, 2.55)
        B.rect(w6[0], w6[1], 0.5, 1.45, 4.3, 5.85, mullions=3)
        d6 = FR.seg(-0.75, 0.55, 0.75, 0.55)  # dormer, bolder cheeks/window
        FR.slab(B, -0.98, -0.78, 0.45, 2.35, 3.5, 5.2, "trim")
        FR.slab(B, 0.78, 0.98, 0.45, 2.35, 3.5, 5.2, "trim")
        B.rect(d6[0], d6[1], 0.5, 1.05, 3.78, 5.02, mullions=2)
    return B

if __name__ == '__main__':
    main()
