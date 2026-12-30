#!/usr/bin/env python3
"""Bespoke rebuild: Stedman Foundry (96000370), 2650 Euclid Ave., Helena.
Evidence: three parallel rough-limestone buildings; tall central gable
masses with full-length lower shed appendages; 11 large openings
alternating stone piers (machine shop south); projecting entrance gable
on knee braces; boarded clerestory; star-shaped tie-rod fittings;
3-story pattern house. FOOTPRINT MISMATCH: 42x19m polygon cannot contain
all three — machine shop (south) + foundry (north) + link modelled,
pattern house flagged outside footprint. Frame u along complex (21.6deg)."""
import json, math, struct, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
REPO = next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(REPO/"pipeline")); sys.path.insert(0, str(REPO/"pipeline/manual"))
from sculpt_lib import Frame, install_panelization, ModelSpec, write_model, run_frame_stages
import footprints
FOOTPRINTS=[
 {'gersId':'d0c074b4-41f7-437e-a5ed-36a3afe3ef90','version':2,
  'outline':[[-112.0758781,46.6089411],[-112.076346,46.6088134],[-112.076301,46.6087356],[-112.0763427,46.6087243],[-112.0762956,46.6086427],[-112.075786,46.6087818],[-112.0758781,46.6089411]]},
]
footprints.use(FOOTPRINTS)
import build_nrhp_models as bm
from manual_lib import Builder, plain_texture, P
from render_gltf_png import render
REF, GERS, NAME = "96000370", "d0c074b4-41f7-437e-a5ed-36a3afe3ef90", "Stedman Foundry and Machine Company"
WALL, ROOF, ACCENT, TEXTURE = [0.66, 0.6, 0.5, 1], [0.42, 0.44, 0.46, 1], [0.2, 0.22, 0.24, 1], "stone"
EAVE, TOTAL = 5.2, 7.0
NOTE = "Central eave 5.2m/ridge 7.0m, shed eave 3.4m by photo proportion; Overture ML 6.18m is not a ridge measurement."
ANCHOR = (-112.0761182142857, 46.60879714285714)  # verified sculpt origin, county index.yaml anchor

PANEL = [False, 2.4]  # stage 6: panelize large planes (<=2.4 m panels). The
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
    [18.363, 15.913], [-17.42, 1.797], [-13.978, -6.803], [-17.167, -8.052],
    [-13.565, -17.072], [25.406, -1.696],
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

FR = Frame(2, -1.5, 21.6, panel=PANEL)
U0, U1, EAVE_H, RIDGE, SHED = -19, 23, 5.2, 7.0, 3.4

def mill(B, stage, v_shed0, v_main0, v_main1, v_shed1, south_openings=False):
    FR.walls(B, U0, U1, v_main0, v_main1, EAVE_H)              # tall central bay
    FR.gable(B, U0, U1, v_main0, v_main1, EAVE_H, RIDGE, axis="u", over=0.35)
    FR.walls(B, U0, U1, v_shed0, v_main0, SHED)                # shed appendage(s)
    FR.shed(B, U0, U1, v_shed0, v_main0, SHED, EAVE_H-0.55)
    if v_shed1 > v_main1:
        FR.walls(B, U0, U1, v_main1, v_shed1, SHED)
        FR.shed(B, U0, U1, v_main1, v_shed1, EAVE_H-0.55, SHED)
    if stage >= 2:
        s = FR.seg(U0, v_shed0, U1, v_shed0)
        n = 11 if south_openings else 9
        for i in range(n):                                     # large openings between piers
            B.rect(s[0], s[1], (i+0.5)/n, 2.15, 0.35, 2.95, mullions=2)
        c = FR.seg(U0, v_main0, U1, v_main0)                   # boarded clerestory above shed
        B.strip(c[0], c[1], EAVE_H-0.85, EAVE_H-0.15, "accent", 0.07)
        for ue, vv in ((U0, (v_shed0+v_shed1)/2), (U1, (v_shed0+v_shed1)/2)):
            e = FR.seg(ue, v_shed0, ue, v_shed1)               # end loading doors
            B.rect(e[0], e[1], 0.5, 3.0, 0.05, 3.3, mullions=2)
            B.rect(e[0], e[1], 0.5, 1.4, 4.0, 5.9)             # gable window

def build(stage):
    B = Builder(footprint_pts()); B.c = FR.T(2, -1.5)
    # stage 1+2: two mill buildings + concrete link (pattern house excluded, flagged)
    mill(B, stage, -11, -6, -2, -2, south_openings=True)       # machine shop (south shed only)
    mill(B, stage, -1, 1.5, 5.5, 8)                            # foundry (sheds both sides)
    FR.walls(B, -6, 10, -2, -1, 3.1); FR.cap(B, -6, 10, -2, -1, 3.1)  # concrete link
    if stage >= 2:
        # projecting entrance gable on knee braces, machine shop centre-south
        FR.slab(B, 0.6, 3.4, -12.3, -11, 2.95, 3.15, "roof")
        FR.gable(B, 0.6, 3.4, -12.3, -10.8, 3.15, 4.05, axis="v", over=0.12)
        for u in (0.85, 3.15):
            FR.quad3(B, [(u-0.09, -11.0, 2.0), (u+0.09, -11.0, 2.0),
                         (u+0.09, -12.15, 3.05), (u-0.09, -12.15, 3.05)], "accent")  # knee brace
        FR.chimney(B, 20.5, 3.5, 5.6, 8.0, 0.9)                # brick chimney remnant, foundry east
    if stage >= 5:  # ROUND 5 sculptor: 11-opening stone-pier rhythm + clerestory + knee-braced entrance
        s5 = FR.seg(U0, -11, U1, -11)                           # machine-shop primary (south) elevation
        for i in range(11):                                     # 11 large openings
            B.rect(s5[0], s5[1], (i+0.5)/11, 2.55, 0.30, 3.02, mullions=3)
        for i in range(12):                                     # stone piers alternating
            u = U0 + i*(U1-U0)/11
            FR.box_at(B, u, -11.12, 0.95, 0.42, 0.0, 3.38, "trim")
            B.disc(s5[0], s5[1], i/11, 0.5, 3.62, "accent", 0.16, seg=8)  # star tie-rod anchors
        c5 = FR.seg(U0, -6, U1, -6)                             # boarded clerestory above shed roof
        B.strip(c5[0], c5[1], 4.28, 5.08, "accent", 0.12)
        for i in range(23):
            B.poly(c5[0], c5[1], i/22, 0.14, [(-.5, 4.28), (.5, 4.28), (.5, 5.08), (-.5, 5.08)], "trim", 0.15)
        FR.slab(B, 0.25, 3.75, -12.85, -10.9, 3.02, 3.28, "roof")  # projecting entrance gable, enlarged
        FR.gable(B, 0.25, 3.75, -12.85, -10.75, 3.28, 4.35, axis="v", over=0.14)
        e5 = FR.seg(0.25, -12.85, 3.75, -12.85)
        B.door(e5[0], e5[1], 0.5, 1.7, 0.05, 2.85, double=True, transom=False)
        for u in (0.55, 3.45):                                  # knee braces, thick
            FR.quad3(B, [(u-0.20, -11.0, 1.75), (u+0.20, -11.0, 1.75),
                         (u+0.20, -12.65, 3.18), (u-0.20, -12.65, 3.18)], "accent")
            FR.col(B, u, -12.55, 0, 3.05, 0.13, "accent")
        FR.band(B, U0, U1, -11, -6, 3.30, 3.52, "trim", 0.10)   # shed eave course, separation
        FR.band(B, -6, 10, -2, -1, 0.0, 3.1, "accent", 0.06)    # concrete link recess (3-building separation)
    if stage >= 3:
        w = FR.seg(U0, -11, U0, -2)
        for t in (0.25, 0.5, 0.75):                            # star tie-rod fittings (discs)
            B.disc(w[0], w[1], t, 0.55, 4.3, "accent", 0.10, seg=8)
        FR.band(B, U0, U1, -6, -2, EAVE_H-0.25, EAVE_H, "trim", 0.06)   # open box cornice hint
        FR.band(B, U0, U1, 1.5, 5.5, EAVE_H-0.25, EAVE_H, "trim", 0.06)

    if stage >= 6:  # ROUND 6: panelized planes + limestone coursing, bolder
        # 11-opening piers/star anchors, clerestories both mills, end-gable
        # loading doors, dark link separation (re-judge: limestone flat,
        # complex separation weak; pattern house outside footprint, flagged).
        for (v0, v1, hh) in ((-11, -2, SHED), (-1, 8, SHED)):
            for k in range(5):  # limestone courses on shed walls
                h = 0.55+k*0.62
                FR.band(B, U0, U1, v0, v1, h, h+0.09, "trim", 0.045)
        for (v0, v1) in ((-6, -2), (1.5, 5.5)):  # courses on tall central bays
            for k in range(8):
                h = 0.55+k*0.62
                FR.band(B, U0, U1, v0, v1, h, h+0.09, "trim", 0.045)
        s6 = FR.seg(U0, -11, U1, -11)  # primary elevation, bolder still
        for i in range(11):
            B.rect(s6[0], s6[1], (i+0.5)/11, 2.75, 0.26, 3.08, mullions=3)
        for i in range(12):
            u = U0+i*(U1-U0)/11
            FR.box_at(B, u, -11.16, 1.1, 0.5, 0.0, 3.42, "trim")  # stone piers
            B.disc(s6[0], s6[1], i/11, 0.78, 3.68, "accent", 0.2, seg=8)  # star anchors
            B.disc(s6[0], s6[1], i/11, 0.6, 1.75, "accent", 0.2, seg=8)
        for (vc, vs) in ((1.5, -1), (5.5, 8)):  # foundry clerestories, both sides
            c6 = FR.seg(U0, vc, U1, vc)
            B.strip(c6[0], c6[1], 4.28, 5.08, "accent", 0.12)
            for i in range(23):
                B.poly(c6[0], c6[1], i/22, 0.15,
                       [(-.5, 4.28), (.5, 4.28), (.5, 5.08), (-.5, 5.08)], "trim", 0.15)
            f6 = FR.seg(U0, vs, U1, vs)  # foundry shed openings rhythm
            for i in range(9):
                B.rect(f6[0], f6[1], (i+0.5)/9, 2.6, 0.3, 3.0, mullions=3)
        for ue in (U0, U1):  # end gables: loading doors + windows + stars
            for (va, vb) in ((-11, -2), (-1, 8)):
                e6 = FR.seg(ue, va, ue, vb)
                B.rect(e6[0], e6[1], 0.5, 3.4, 0.05, 3.35, mullions=3)
                B.rect(e6[0], e6[1], 0.5, 1.7, 3.95, 6.0, mullions=2)
                for t in (0.18, 0.82):
                    B.disc(e6[0], e6[1], t, 0.7, 4.5, "accent", 0.14, seg=8)
            FR.box_at(B, ue, -1.5, 0.5, 1.1, 0, 3.4, "accent")  # dark separation slot
        FR.slab(B, -6.2, 10.2, -2.05, -0.95, 3.05, 3.32, "trim")  # link coping
        FR.band(B, U0, U1, -11, -2, 3.34, 3.56, "trim", 0.12)  # shed eave courses
        FR.band(B, U0, U1, -1, 8, 3.34, 3.56, "trim", 0.12)
        for i in range(15):  # corrugated roof ribs, machine-shop shed + main slope
            u = -18.2+i*2.9
            FR.quad3(B, [(u-0.06, -11.3, SHED+0.04), (u+0.06, -11.3, SHED+0.04),
                         (u+0.06, -6.0, EAVE_H-0.5), (u-0.06, -6.0, EAVE_H-0.5)], "trim")
            FR.quad3(B, [(u-0.06, -6.3, EAVE_H+0.04), (u+0.06, -6.3, EAVE_H+0.04),
                         (u+0.06, -4.0, RIDGE+0.04), (u-0.06, -4.0, RIDGE+0.04)], "trim")
            FR.quad3(B, [(u-0.06, 8.3, SHED+0.04), (u+0.06, 8.3, SHED+0.04),
                         (u+0.06, 5.5, EAVE_H-0.5), (u-0.06, 5.5, EAVE_H-0.5)], "trim")
        FR.slab(B, U0, U1, -4.18, -3.82, RIDGE-0.06, RIDGE+0.14, "trim")  # ridge caps
        FR.slab(B, U0, U1, 3.32, 3.68, RIDGE-0.06, RIDGE+0.14, "trim")
        e7 = FR.seg(0.25, -12.85, 3.75, -12.85)  # entrance, bolder
        B.door(e7[0], e7[1], 0.5, 1.95, 0.05, 2.95, double=True, transom=False)
        for u in (0.5, 3.5):
            FR.col(B, u, -12.6, 0, 3.1, 0.17, "accent")
            FR.quad3(B, [(u-0.24, -11.0, 1.65), (u+0.24, -11.0, 1.65),
                         (u+0.24, -12.7, 3.22), (u-0.24, -12.7, 3.22)], "accent")
        FR.quad3(B, [(0.15, -12.95, 3.3), (2.0, -12.95, 4.42),
                     (2.0, -12.78, 4.42), (0.15, -12.78, 3.3)], "trim")  # bargeboards
        FR.quad3(B, [(3.85, -12.95, 3.3), (2.0, -12.95, 4.42),
                     (2.0, -12.78, 4.42), (3.85, -12.78, 3.3)], "trim")
        for i in range(3):
            FR.slab(B, 0.7, 3.3, -13.9+i*0.35, -12.85, 0, 0.1+i*0.09, "trim")
        for k in range(5):  # chimney brick courses
            FR.box_at(B, 20.5, 3.5, 1.0, 1.0, 5.9+k*0.42, 6.04+k*0.42, "trim")
    return B

if __name__ == '__main__':
    main()
