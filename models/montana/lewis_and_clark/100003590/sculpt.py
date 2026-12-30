#!/usr/bin/env python3
"""Bespoke rebuild: Lyman-Neel Residence (100003590), 309 N. Rodney St.
Evidence: faces west, stucco over clapboard, two-story rectangular +
one-story rear addition, steeply pitched intersecting gables, pyramidal
roof caps attic on west, open porch spans facade on six Ionic columns,
glass bay-vestibule centre, bay windows both stories south, leaded-glass
transom, south exterior brick chimney, saltbox rear addition ridge E-W.
Frame: u north->south along west facade, v east inward (rotated grid)."""
import json, math, struct, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
REPO = next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(REPO/"pipeline")); sys.path.insert(0, str(REPO/"pipeline/manual"))
from sculpt_lib import Frame, install_panelization, ModelSpec, write_model, run_frame_stages
import footprints
FOOTPRINTS=[
 {'gersId':'cb88f821-2d7f-403a-9548-6daec941b387','version':2,
  'outline':[[-112.0330848,46.5872943],[-112.0331543,46.58732],[-112.0331846,46.5872871],[-112.0331969,46.5872927],[-112.0332179,46.5872674],[-112.0332039,46.5872626],[-112.0332354,46.5872229],[-112.0331064,46.5871735],[-112.0330935,46.5871888],[-112.0329879,46.5871467],[-112.0329383,46.5872072],[-112.0330258,46.5872446],[-112.0330077,46.587269],[-112.0330089,46.5872742],[-112.0330766,46.5872971],[-112.0330848,46.5872943]]},
]
footprints.use(FOOTPRINTS)
import build_nrhp_models as bm
from manual_lib import Builder, plain_texture, P
from render_gltf_png import render
REF, GERS, NAME = "100003590", "cb88f821-2d7f-403a-9548-6daec941b387", "Lyman-Neel Residence"
WALL, ROOF, ACCENT, TEXTURE = [0.92, 0.88, 0.78, 1], [0.24, 0.22, 0.22, 1], [0.2, 0.24, 0.28, 1], "ashlar"
EAVE, TOTAL = 6.1, 9.5
NOTE = "Eave 6.1m/ridge 9.5m by photo proportion (two stories + attic); Overture ML 4.94m set aside as one-story."
ANCHOR = (-112.03310048125, 46.58725265)  # verified sculpt origin, county index.yaml anchor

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
    [1.2, 4.604], [-4.117, 7.445], [-6.435, 3.808], [-7.376, 4.427],
    [-8.983, 1.63], [-7.912, 1.1], [-10.322, -3.289], [-0.453, -8.749],
    [0.534, -7.058], [8.613, -11.712], [12.408, -5.024], [5.713, -0.89],
    [7.098, 1.807], [7.006, 2.382], [1.827, 4.914],
    ]


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, NOTE, photo_credit='NRHP nomination (see README.md)')
def write_candidate(B, slug, stage=3):
    # stage 8: lighter weathered shingle roof (judge: overscaled dark mass)
    roof = [0.40, 0.37, 0.34, 1] if stage >= 8 else ROOF
    spec = ModelSpec(REF, NAME, GERS, WALL, roof, [0.52, 0.30, 0.22, 1], TEXTURE,
                     EAVE, TOTAL, NOTE, photo_credit='NRHP nomination (see README.md)') if stage >= 7 else SPEC
    return write_model(spec, B.g, HERE, slug, stage=stage,
                       texture_from_stage=5, wall_color_from_stage=5,
                       extras={"nrhpRef": REF, "gersId": GERS, "anchorLonLat": list(ANCHOR),
        "anchorMethod": "verified sculpt origin (footprint-ring vertex mean), county index.yaml anchor",
        "heightNote": NOTE,
        "inference": "Bespoke manual sculpt from nomination evidence (README.md); "
                     "no photo textures; unseen elevations inferred and labelled.", **({"stage": stage} if stage >= 5 else {})})

def main():
    run_frame_stages(REF, NAME, HERE, (1, 2, 3, 5, 6, 7, 8), 8, build,
                     write_candidate, render, panel=PANEL, panel_stage=6, argv_stages=True)

FR = Frame(-9.0, 1.6, -119.0, panel=PANEL)  # eu = (-0.485,-0.875) N->S, ev east inward
EAVE_H, RIDGE = 6.1, 9.5

def build7(B, stage=7):
    # ROUND 7 REBUILD aligned to footprint decomposition (judge round 6:
    # blank wall, navy thin chimneys, hidden vestibule/columns, messy roof).
    # Footprint in frame uv: main block u-7.5..4.9 x v1.2..14.0 (12.4x12.8),
    # west jog u-3.3..0 x v0..1.2 = glass bay-vestibule, rear addition
    # u-5.0..3.1 x v14.0..21.9. Earlier stages sat ~6 m south of this.
    # Glass = roof mat (dark); accent (stage 7) = brick.
    FR.walls(B, -7.5, 4.9, 1.2, 14.0, EAVE_H)                    # main 2-story block
    FR.walls(B, -3.3, 0.0, 0.0, 1.2, 3.55)                       # vestibule jog (footprint)
    FR.walls(B, -5.0, 3.1, 14.0, 21.9, 3.0)                      # rear 1-story addition
    # Roofs: one clean intersecting system, no checkered ridge caps.
    FR.gable(B, -7.5, 4.9, 1.2, 14.0, EAVE_H, RIDGE, axis="v", over=0.35)  # main E-W ridge
    FR.hip(B, -7.7, -2.2, 0.9, 6.4, EAVE_H+0.15, 9.35, 2.1)     # pyramidal attic cap, west/north
    FR.gable(B, -3.6, 0.3, 0.9, 7.5, EAVE_H, 9.05, axis="v", over=0.25)  # front cross gable over vestibule
    FR.shed(B, -5.0, 3.1, 13.8, 22.1, 4.05, 3.05, over=0.2)      # saltbox slope, rear
    FR.tri(B, (-5.0, 14.0, 3.0), (-5.0, 21.9, 3.0), (-5.0, 14.0, 4.05))
    FR.tri(B, (3.1, 21.9, 3.0), (3.1, 14.0, 3.0), (3.1, 14.0, 4.05))
    FR.slab(B, -1.48, -1.12, 0.9, 14.2, RIDGE-0.12, RIDGE+0.14, "trim")  # single ridge cap
    # Open porch spans west facade: floor, flat roof/entablature, 6 Ionic cols
    FR.slab(B, -7.7, 5.1, -1.15, 1.25, 0, 0.5, "trim")
    FR.slab(B, -7.85, 5.25, -1.35, 1.35, 3.55, 3.90, "roof")
    FR.slab(B, -7.85, 5.25, -1.42, -1.05, 3.30, 3.95, "trim")    # entablature
    for u in (-7.25, -6.35, -3.55, 0.25, 3.85, 4.65):           # six Ionic columns
        FR.col(B, u, -0.95, 0.5, 3.55, 0.24, "trim")
        FR.box_at(B, u, -0.95, 0.62, 0.62, 3.26, 3.58, "trim")   # capital
        FR.box_at(B, u, -0.95, 0.58, 0.58, 0.5, 0.80, "trim")    # base
    # Centred glass bay-vestibule in the footprint jog + leaded transom
    FR.slab(B, -3.25, -0.05, -0.10, 0.10, 0.5, 3.55, "roof")     # glazed front
    FR.slab(B, -3.30, -3.10, 0.0, 1.2, 0.5, 3.55, "roof")
    FR.slab(B, -0.20, 0.0, 0.0, 1.2, 0.5, 3.55, "roof")          # glazed cheeks
    for u in (-3.15, -2.40, -1.65, -0.90, -0.15):
        FR.col(B, u, -0.02, 0.5, 3.55, 0.08, "trim")             # mullions
    FR.slab(B, -3.38, 0.08, -0.16, 0.16, 3.02, 3.34, "trim")     # leaded transom band
    w = FR.seg(-7.5, 1.2, 4.9, 1.2)                              # west facade rhythm
    for t in (0.10, 0.90):
        B.rect(w[0], w[1], t, 1.30, 1.10, 3.0, mat="roof", mullions=2)
        B.rect(w[0], w[1], t, 1.30, 4.10, 5.90, mat="roof", mullions=2)
    B.rect(w[0], w[1], 0.50, 2.0, 4.05, 5.95, mat="roof", mullions=3)  # upper bay, centred
    # South facade: two-story bay + exterior BRICK chimney (accent=brick)
    FR.slab(B, 4.9, 6.05, 4.2, 8.2, 0, 6.0, "wall")              # south bay projection
    FR.hip(B, 4.8, 6.2, 4.05, 8.35, 6.0, 7.15, 1.4)
    sb = FR.seg(6.05, 4.2, 6.05, 8.2)
    B.rect(sb[0], sb[1], 0.5, 2.2, 0.95, 3.05, mat="roof", mullions=3)
    B.rect(sb[0], sb[1], 0.5, 2.2, 3.18, 3.58, mat="roof")       # leaded transom
    B.rect(sb[0], sb[1], 0.5, 2.2, 4.05, 5.80, mat="roof", mullions=3)
    for v in (4.35, 8.05): FR.box_at(B, 6.0, v, 0.36, 0.36, 0, 6.0, "trim")
    FR.band(B, 4.9, 6.05, 4.2, 8.2, 3.08, 3.36, "trim", 0.10)
    s = FR.seg(4.9, 1.2, 4.9, 14.0)                              # south main wall
    for t in (0.12, 0.82):
        B.rect(s[0], s[1], t, 1.25, 1.10, 3.0, mat="roof", mullions=2)
        B.rect(s[0], s[1], t, 1.25, 4.10, 5.90, mat="roof", mullions=2)
    FR.box_at(B, 5.45, 11.6, 1.25, 1.25, 0, 8.55, "accent")     # brick chimney mass
    for k in range(9):
        FR.box_at(B, 5.45, 11.6, 1.38, 1.38, 0.55+k*0.88, 0.72+k*0.88, "trim")
    FR.box_at(B, 5.45, 11.6, 1.55, 1.55, 8.42, 8.78, "trim")     # cap
    # East main wall above saltbox (blank in round 6): regular fenestration,
    # labelled inference; north wall likewise.
    e = FR.seg(4.9, 14.0, -7.5, 14.0)
    for t in (0.16, 0.38, 0.62, 0.84):
        B.rect(e[0], e[1], t, 1.30, 4.10, 5.90, mat="roof", mullions=2)
    for t in (0.08, 0.94):
        B.rect(e[0], e[1], t, 1.20, 1.10, 3.0, mat="roof", mullions=2)
    n = FR.seg(-7.5, 14.0, -7.5, 1.2)
    for t in (0.22, 0.50, 0.78):
        B.rect(n[0], n[1], t, 1.20, 1.10, 3.0, mat="roof", mullions=2)
        B.rect(n[0], n[1], t, 1.20, 4.10, 5.90, mat="roof", mullions=2)
    # Rear saltbox: side/rear windows + door, eave course, slope seams
    for seg_, ts in [(FR.seg(3.1, 14.0, 3.1, 21.9), (0.25, 0.55, 0.85)),
                     (FR.seg(-5.0, 21.9, -5.0, 14.0), (0.30, 0.70))]:
        for t in ts: B.rect(seg_[0], seg_[1], t, 1.15, 1.0, 2.6, mat="roof", mullions=2)
    r = FR.seg(-5.0, 21.9, 3.1, 21.9)
    for t in (0.22, 0.78): B.rect(r[0], r[1], t, 1.20, 1.0, 2.6, mat="roof", mullions=2)
    B.door(r[0], r[1], 0.5, 1.10, 0.05, 2.5, transom=False)
    B.rect(r[0], r[1], 0.5, 0.95, 0.10, 2.45, mat="roof", trim=False)  # door leaf dark (accent=brick)
    FR.band(B, -5.0, 3.1, 14.0, 21.9, 2.78, 3.04, "trim", 0.08)
    for k in range(5):
        v = 14.8+k*1.55; h = 4.05-(v-13.8)*(1.0/8.3)
        FR.quad3(B, [(-5.05, v, h+0.05), (3.15, v, h+0.05),
                     (3.15, v+0.18, h+0.03), (-5.05, v+0.18, h+0.03)], "trim")
    # Stucco banding, cornice, corner pilasters, brick/stone foundation
    for h in (3.28, EAVE_H-0.32):
        FR.band(B, -7.5, 4.9, 1.2, 14.0, h, h+0.28, "trim", 0.08)
    for (cu, cv) in ((-7.5, 1.2), (4.9, 1.2), (-7.5, 14.0), (4.9, 14.0)):
        FR.box_at(B, cu, cv, 0.46, 0.46, 0, EAVE_H, "trim")
    FR.band(B, -7.5, 4.9, 1.2, 14.0, 0, 0.62, "accent", 0.09)
    FR.band(B, -5.0, 3.1, 14.0, 21.9, 0, 0.50, "accent", 0.09)
    FR.box_at(B, -1.3, 17.5, 0.85, 0.85, 3.2, 5.6, "accent")     # rear chimney, brick
    FR.box_at(B, -1.3, 17.5, 1.05, 1.05, 5.45, 5.72, "trim")
    if stage >= 8:  # ROUND 8 (judge r7: vestibule/Ionic indistinct, roof
        # overscaled dark/messy, porch roof black slab, X-glazed openings)
        # porch roof: pale deck + dentilled entablature, not a black slab
        FR.slab(B, -7.9, 5.3, -1.40, 1.40, 3.88, 4.06, "trim")
        for i in range(26):
            FR.box_at(B, -7.6+i*0.50, -1.30, 0.24, 0.24, 3.18, 3.52, "trim")  # dentils
        for u in (-7.25, -6.35, -3.55, 0.25, 3.85, 4.65):  # Ionic volutes
            FR.box_at(B, u-0.34, -1.02, 0.26, 0.26, 3.30, 3.62, "trim")
            FR.box_at(B, u+0.34, -1.02, 0.26, 0.26, 3.30, 3.62, "trim")
            FR.col(B, u, -0.95, 0.80, 3.26, 0.27, "trim")
        # glass bay-vestibule: bold cream glazing grid proud of the glass,
        # leaded transom as brick-accent diamond band, centred door leaf
        for u in (-3.28, -2.46, -1.65, -0.84, -0.02):
            FR.slab(B, u-0.09, u+0.09, -0.30, -0.12, 0.45, 3.62, "trim")
        for h in (0.45, 1.55, 2.95, 3.50):
            FR.slab(B, -3.38, 0.08, -0.30, -0.12, h, h+0.16, "trim")
        for i in range(6):  # leaded diamonds in transom
            u = -3.05+i*0.55
            FR.quad3(B, [(u, -0.34, 3.10), (u+0.20, -0.34, 3.28),
                         (u, -0.34, 3.46), (u-0.20, -0.34, 3.28)], "accent")
        FR.slab(B, -2.02, -1.28, -0.34, -0.16, 0.50, 2.95, "accent")  # door leaf
        FR.slab(B, -1.90, -1.40, -0.40, -0.30, 1.75, 2.75, "roof")    # door glass
        # upper centred bay: same glazing grid (two-story bay read)
        for u in (-2.62, -1.65, -0.68):
            FR.slab(B, u-0.08, u+0.08, 0.92, 1.10, 4.0, 6.0, "trim")
        FR.slab(B, -2.72, -0.58, 0.92, 1.10, 5.88, 6.06, "trim")
        FR.slab(B, -2.72, -0.58, 0.92, 1.10, 3.98, 4.16, "trim")
        # roof: shingle courses on both main slopes + clean hip ridges
        for k in range(5):
            du = 1.15+k*1.12; h = RIDGE-0.55-k*0.62
            FR.quad3(B, [(-1.3-du, 0.95, h), (-1.3-du, 14.25, h),
                         (-1.42-du, 14.25, h-0.10), (-1.42-du, 0.95, h-0.10)], "trim")
            FR.quad3(B, [(-1.3+du, 14.25, h), (-1.3+du, 0.95, h),
                         (-1.18+du, 0.95, h-0.10), (-1.18+du, 14.25, h-0.10)], "trim")
        FR.slab(B, -1.50, -1.10, 0.85, 14.35, RIDGE-0.06, RIDGE+0.20, "trim")  # ridge cap
        for (u0, v0) in ((-7.7, 0.9), (-2.2, 0.9), (-7.7, 6.4), (-2.2, 6.4)):
            FR.quad3(B, [(u0, v0, EAVE_H+0.22), (u0, v0, EAVE_H+0.42),
                         (-4.95, 3.65, 9.42), (-4.95, 3.65, 9.22)], "trim")  # pyramid hip ridges
        FR.slab(B, -3.75, 0.45, 0.78, 1.02, EAVE_H-0.05, EAVE_H+0.22, "trim")  # cross-gable eave
        # openings: solid dark sash + cream cross mullions (kill X-glazing)
        def sash(seg_, t, w, h0, h1):
            B.rect(seg_[0], seg_[1], t, w, h0, h1, mat="roof", trim=False)
            B.poly(seg_[0], seg_[1], t, 0.09, [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)], "trim", 0.14)
            B.poly(seg_[0], seg_[1], t, w, [(-.5, (h0+h1)/2-0.05), (.5, (h0+h1)/2-0.05),
                                            (.5, (h0+h1)/2+0.05), (-.5, (h0+h1)/2+0.05)], "trim", 0.14)
        w8 = FR.seg(-7.5, 1.2, 4.9, 1.2)
        for t in (0.10, 0.90):
            sash(w8, t, 1.30, 1.10, 3.0); sash(w8, t, 1.30, 4.10, 5.90)
        s8 = FR.seg(4.9, 1.2, 4.9, 14.0)
        for t in (0.12, 0.82):
            sash(s8, t, 1.25, 1.10, 3.0); sash(s8, t, 1.25, 4.10, 5.90)
        sb8 = FR.seg(6.05, 4.2, 6.05, 8.2)
        sash(sb8, 0.5, 2.2, 0.95, 3.05); sash(sb8, 0.5, 2.2, 4.05, 5.80)
        e8 = FR.seg(4.9, 14.0, -7.5, 14.0)
        for t in (0.16, 0.38, 0.62, 0.84): sash(e8, t, 1.30, 4.10, 5.90)
        n8 = FR.seg(-7.5, 14.0, -7.5, 1.2)
        for t in (0.22, 0.50, 0.78):
            sash(n8, t, 1.20, 1.10, 3.0); sash(n8, t, 1.20, 4.10, 5.90)
    return B

def build(stage):
    B = Builder(footprint_pts()); B.c = FR.T(-1.3, 8)
    if stage >= 7:
        return build7(B, stage)
    # stage 1: main block + rear saltbox addition + intersecting roofs
    FR.walls(B, 0, 11, 0, 9, EAVE_H)
    FR.gable(B, 0, 11, 0, 9, EAVE_H, RIDGE, axis="v")          # main E-W ridge
    FR.gable(B, 0, 5.2, -0.2, 6.5, EAVE_H, 9.1, axis="v", over=0.25)  # north front gable mass
    FR.hip(B, 3.4, 7.6, -0.4, 3.8, EAVE_H+0.55, 9.35, 2.0)    # pyramidal attic cap, west
    if stage >= 5:  # ROUND 5: rear addition = documented ONE-story saltbox (was near-2-story blank)
        FR.walls(B, 2, 9, 9, 17, 3.0)
        FR.shed(B, 2, 9, 8.8, 17.2, 4.05, 3.05)
        FR.tri(B, (2, 9, 3.0), (2, 17, 3.0), (2, 9, 4.05)); FR.tri(B, (9, 17, 3.0), (9, 9, 3.0), (9, 9, 4.05))
    else:
        FR.walls(B, 2, 9, 9, 17, 3.3)                          # rear addition
        FR.shed(B, 2, 9, 8.8, 17.2, 5.6, 3.35)                 # saltbox slope
        FR.tri(B, (2, 9, 3.3), (2, 17, 3.3), (2, 9, 5.6)); FR.tri(B, (9, 17, 3.3), (9, 9, 3.3), (9, 9, 5.6))
    if stage >= 2:
        FR.slab(B, -0.2, 11.2, -2.1, 0, 0, 0.5, "trim")        # porch floor (stone)
        FR.slab(B, -0.35, 11.35, -2.25, 0.1, 3.55, 3.85, "roof")  # near-flat porch roof
        for u in (0.25, 1.05, 4.35, 6.65, 9.95, 10.75):        # six Ionic columns (pairs at corners/entry)
            FR.col(B, u, -1.85, 0.5, 3.55, 0.15)
        if stage < 5: FR.slab(B, 4.45, 6.55, -1.15, 0, 0.5, 3.55, "accent")  # glass bay-vestibule (stage5: glazed frame below)
        w = FR.seg(0, 0, 11, 0)
        B.door(w[0], w[1], 0.5, 1.05, 0.5, 2.85)
        for t in (0.16, 0.84):
            B.rect(w[0], w[1], t, 1.0, 1.25, 2.85); B.rect(w[0], w[1], t, 1.0, 4.25, 5.75)
        B.rect(w[0], w[1], 0.5, 1.1, 4.25, 5.75)
        # south two-story bay
        FR.slab(B, 11, 12.15, 2.6, 6.4, 0, 6.0, "wall")
        FR.hip(B, 10.9, 12.3, 2.45, 6.55, 6.0, 7.15, 1.5)
        sb = FR.seg(12.15, 2.6, 12.15, 6.4)
        B.rect(sb[0], sb[1], 0.5, 1.7, 1.05, 2.95, mullions=2)  # picture + leaded transom
        B.rect(sb[0], sb[1], 0.5, 1.7, 3.15, 3.55)
        B.rect(sb[0], sb[1], 0.5, 1.7, 4.15, 5.65, mullions=2)
        FR.chimney(B, 11.35, 8.2, 0, 8.3, 0.85)                 # south exterior chimney
        n = FR.seg(0, 9, 0, 0)
        B.rect(n[0], n[1], 0.35, 0.85, 4.25, 5.75); B.rect(n[0], n[1], 0.55, 0.85, 4.25, 5.75)
        B.rect(n[0], n[1], 0.45, 0.9, 1.25, 2.85)
        for t in (0.25, 0.5, 0.75):                             # rear addition north windows
            r = FR.seg(2, 9, 2, 17); B.rect(r[0], r[1], t, 0.9, 1.15, 2.6)
    if stage >= 5:  # ROUND 5 sculptor: centred glass bay-vestibule, 2-story bay behind Ionic porch
        FR.slab(B, 4.35, 6.65, -1.28, -1.08, 0.5, 3.55, "accent")  # glazed front
        FR.slab(B, 4.35, 4.55, -1.28, 0, 0.5, 3.55, "accent"); FR.slab(B, 6.45, 6.65, -1.28, 0, 0.5, 3.55, "accent")  # glazed cheeks
        for u in (4.45, 5.02, 5.5, 5.98, 6.55): FR.col(B, u, -1.22, 0.5, 3.55, 0.07, "trim")  # vestibule mullions
        FR.slab(B, 4.30, 6.70, -1.35, 0.05, 3.02, 3.30, "trim")  # leaded-glass transom band
        FR.slab(B, 4.30, 6.70, -1.38, 0.08, 3.48, 3.72, "trim")  # vestibule cap
        w5 = FR.seg(0, 0, 11, 0)                                # upper bay window, centred, behind porch
        B.rect(w5[0], w5[1], 0.5, 1.9, 4.05, 5.95, mullions=3)
        B.poly(w5[0], w5[1], 0.5, 2.15, [(-.5, 5.95), (.5, 5.95), (.5, 6.22), (-.5, 6.22)], "trim", 0.10)
        for u in (0.25, 1.05, 4.35, 6.65, 9.95, 10.75):         # Ionic columns read
            FR.col(B, u, -1.85, 0.5, 3.55, 0.20, "trim")
            FR.box_at(B, u, -1.85, 0.52, 0.52, 3.32, 3.58, "trim")  # capitals
        r5 = FR.seg(2, 17, 9, 17)                               # rear addition windows (one-story)
        for t in (0.25, 0.5, 0.75): B.rect(r5[0], r5[1], t, 0.95, 1.05, 2.55)
        FR.band(B, 2, 9, 9, 17, 2.78, 3.02, "trim", 0.07)       # rear eave course
    if stage >= 3:
        FR.band(B, 0, 11, 0, 9, 0, 0.55, "trim", 0.05)          # stone foundation
        FR.band(B, 0, 11, 0, 9, EAVE_H-0.3, EAVE_H, "trim", 0.06)  # cornice
        for u in (2.2, 8.8):                                    # shed dormers
            FR.slab(B, u-0.6, u+0.6, 0.4, 2.2, 6.5, 7.6, "wall")
            FR.shed(B, u-0.7, u+0.7, 0.3, 2.3, 7.85, 7.6)
            d = FR.seg(u-0.6, 0.4, u+0.6, 0.4); B.rect(d[0], d[1], 0.5, 0.7, 6.75, 7.45)
        FR.chimney(B, 5.5, 10.5, 4.6, 7.4, 0.7)                 # interior-slope chimney

    if stage >= 6:  # ROUND 6: panelized planes + fenestration on the elevations
        # the render actually shows (south bay / rear saltbox / east), roof
        # ridge caps + dormers (re-judge: vestibule faces away, roof messy).
        sb = FR.seg(12.15, 2.6, 12.15, 6.4)  # south two-story bay, bolder
        B.rect(sb[0], sb[1], 0.5, 2.1, 0.95, 3.05, mullions=3)
        B.rect(sb[0], sb[1], 0.5, 2.1, 4.05, 5.8, mullions=3)
        for v in (2.75, 6.25): FR.box_at(B, 12.1, v, 0.34, 0.34, 0, 6.0, "trim")
        FR.band(B, 11, 12.15, 2.6, 6.4, 3.08, 3.34, "trim", 0.09)  # bay string course
        s6 = FR.seg(11, 0, 11, 9)  # south main wall windows flanking bay
        for t in (0.14, 0.86):
            B.rect(s6[0], s6[1], t, 1.15, 1.2, 2.9, mullions=2)
            B.rect(s6[0], s6[1], t, 1.15, 4.2, 5.8, mullions=2)
        r6 = FR.seg(9, 9, 9, 17)  # rear saltbox side elevation
        for t in (0.25, 0.55, 0.85):
            B.rect(r6[0], r6[1], t, 1.1, 1.05, 2.6, mullions=2)
        r7 = FR.seg(2, 17, 9, 17)  # rear elevation, bolder + door
        for t in (0.22, 0.78): B.rect(r7[0], r7[1], t, 1.15, 1.05, 2.6, mullions=2)
        B.door(r7[0], r7[1], 0.5, 1.05, 0.05, 2.45, transom=False)
        for k in range(5):  # saltbox slope seams
            v = 9.6+k*1.6; h = 4.05-(v-8.8)*(1.0/8.4)
            FR.quad3(B, [(1.95, v, h+0.04), (9.05, v, h+0.04),
                         (9.05, v+0.16, h+0.02), (1.95, v+0.16, h+0.02)], "trim")
        for h in (1.55, 3.15, 4.75):  # stucco banding, main block
            FR.band(B, 0, 11, 0, 9, h, h+0.11, "trim", 0.055)
        for (cu, cv) in ((0, 0), (11, 0), (0, 9), (11, 9)):  # corner pilasters
            FR.box_at(B, cu, cv, 0.42, 0.42, 0, EAVE_H, "trim")
        FR.slab(B, 5.32, 5.68, -0.25, 9.25, RIDGE-0.1, RIDGE+0.16, "trim")  # main ridge cap
        FR.slab(B, 2.42, 2.78, -0.35, 6.65, 8.98, 9.24, "trim")  # front-gable ridge cap
        for v in (1.6, 7.4):  # dormers on the south-facing main slope
            FR.slab(B, 9.7, 11.25, v-0.65, v+0.65, 6.35, 7.55, "wall")
            FR.gable(B, 9.6, 11.35, v-0.75, v+0.75, 7.55, 8.25, axis="u", over=0.1)
            d = FR.seg(11.25, v-0.65, 11.25, v+0.65)
            B.rect(d[0], d[1], 0.5, 0.85, 6.6, 7.4, mullions=2)
        for u in (0.25, 1.05, 4.35, 6.65, 9.95, 10.75):  # Ionic porch, bolder
            FR.col(B, u, -1.85, 0.5, 3.55, 0.25, "trim")
            FR.box_at(B, u, -1.85, 0.62, 0.62, 3.28, 3.6, "trim")
            FR.box_at(B, u, -1.85, 0.58, 0.58, 0.5, 0.78, "trim")
        FR.slab(B, -0.4, 11.4, -2.32, -2.02, 3.5, 3.92, "trim")  # porch entablature
        w6 = FR.seg(0, 0, 11, 0)  # front facade rhythm behind porch
        for t in (0.16, 0.84):
            B.rect(w6[0], w6[1], t, 1.25, 1.15, 2.95, mullions=2)
            B.rect(w6[0], w6[1], t, 1.25, 4.15, 5.85, mullions=2)
        for k in range(9):  # south chimney brick courses
            FR.box_at(B, 11.35, 8.2, 0.94, 0.94, 0.5+k*0.85, 0.68+k*0.85, "trim")
        FR.band(B, 0, 11, 0, 9, 0, 0.62, "accent", 0.07)  # stone foundation, dark
    return B

if __name__ == '__main__':
    main()
