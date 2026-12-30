#!/usr/bin/env python3
"""Bespoke rebuild: Summit Lodge (90000723), Helena National Forest.
Evidence: board-and-batten wood frame, 60x25ft with 5ft jog at north end,
log pier foundation, rolled green asphalt roof, full-width east front
porch with log supports + unpeeled log railings, letter "M" in log at
railing centre, massive stone chimney through porch roof at north end,
6-light sliding sash, large plate glass north end. Frame: u north along
east facade, v west inward; footprint rectangle read as cabin+porch."""
import json, math, struct, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
REPO = next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(REPO/"pipeline")); sys.path.insert(0, str(REPO/"pipeline/manual"))
from sculpt_lib import Frame, install_panelization, ModelSpec, write_model, run_frame_stages
import footprints
FOOTPRINTS=[
 {'gersId':'bdf61312-c44d-4ecf-9fe2-ca45840e00e6','version':4,
  'outline':[[-112.453754,46.797175],[-112.453648,46.797231],[-112.453788,46.797356],[-112.453894,46.7973],[-112.453754,46.797175]]},
]
footprints.use(FOOTPRINTS)
import build_nrhp_models as bm
from manual_lib import Builder, plain_texture, P
from render_gltf_png import render
REF, GERS, NAME = "90000723", "bdf61312-c44d-4ecf-9fe2-ca45840e00e6", "Summit Lodge"
WALL, ROOF, ACCENT, TEXTURE = [0.45, 0.34, 0.24, 1], [0.22, 0.38, 0.28, 1], [0.34, 0.24, 0.15, 1], "clapboard"
EAVE, TOTAL = 4.21, 5.76
NOTE = "Eave 4.21m/ridge 5.76m from index (Overture height); 60x25ft cabin per nomination."
ANCHOR = (-112.4537676, 46.7972474)  # verified sculpt origin, county index.yaml anchor

PANEL = [False, 1.5]  # stage 6: panelize large planes (<=1.5 m panels). The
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
    [1.036, -8.003], [9.114, -1.813], [-1.555, 12.005], [-9.633, 5.814],
    ]


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL, NOTE, photo_credit='NRHP nomination (see README.md)')
def write_candidate(B, slug, stage=3):
    # stage 8: weathered rolled-green roof, lighter so it stops dominating
    spec = ModelSpec(REF, NAME, GERS, WALL, [0.34, 0.50, 0.38, 1], ACCENT,
                     TEXTURE, EAVE, TOTAL, NOTE,
                     photo_credit='NRHP nomination (see README.md)') if stage >= 8 else SPEC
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

FR = Frame(3.75, 5.1, 127.8, panel=PANEL)  # origin east-facade midpoint, u north
EAVE_H, RIDGE = 4.21, 5.76

def build(stage):
    B = Builder(footprint_pts()); B.c = FR.T(0, 5.5)
    # stage 1: cabin mass + north jog + porch mass + gable roof
    FR.walls(B, -9, 9, 2.3, 9.9, EAVE_H)
    FR.walls(B, 6.2, 9, 9.9, 11.4, EAVE_H)                    # 5ft north jog
    FR.gable(B, -9, 9, 2.3, 9.9, EAVE_H, RIDGE, axis="u")
    FR.shed(B, -9.2, 9.2, -0.2, 2.5, 3.15, 3.95)              # porch roof
    if stage >= 2:
        for u in (-8.6, -6.4, -4.2, -2.0, 0.2, 2.4, 4.6, 6.8, 8.7):  # log porch posts
            FR.col(B, u, 0.25, 0, 3.2, 0.14, "accent")
        FR.slab(B, -9, 9, 0.12, 0.38, 0.95, 1.10, "accent")   # log railing top rail
        FR.slab(B, -9, 9, 0.12, 0.38, 0.30, 0.42, "accent")
        e = FR.seg(-9, 2.3, 9, 2.3)                           # cabin east wall behind porch
        for t in (0.14, 0.30, 0.62, 0.78): B.rect(e[0], e[1], t, 1.15, 1.25, 2.75, mullions=2)
        B.door(e[0], e[1], 0.46, 1.05, 0.05, 2.45, transom=False)
        n = FR.seg(9, 2.3, 9, 11.4)                           # north end plate glass
        B.rect(n[0], n[1], 0.45, 2.6, 1.0, 3.1, mullions=3)
        s = FR.seg(-9, 9.9, -9, 2.3)
        B.rect(s[0], s[1], 0.5, 1.15, 1.25, 2.75, mullions=2)
        w = FR.seg(9, 9.9, -9, 9.9)                           # west rear (inferred)
        for t in (0.2, 0.4, 0.6, 0.8): B.rect(w[0], w[1], t, 1.15, 1.25, 2.75, mullions=2)
        FR.box_at(B, 8.1, 1.15, 1.25, 1.25, 0, 5.1, "trim")     # massive stone chimney thru porch roof
        FR.box_at(B, 8.1, 1.15, 1.5, 1.5, 4.95, 5.18, "trim")
    if stage >= 5:  # ROUND 5 sculptor: rebuild east porch as attached full-length porch
        FR.slab(B, -9.2, 9.2, -0.35, 2.45, 0.0, 0.28, "accent")  # porch deck, attached full length
        for i in range(9):                                      # own shed roof, subdivided panels (reads flat/shed, not main roof)
            u0 = -9.3 + i*2.07
            FR.shed(B, u0, u0+2.02, -0.55, 2.55, 3.02, 3.88)
        FR.slab(B, -9.35, 9.35, -0.62, -0.38, 2.82, 3.08, "accent")  # porch fascia beam
        for u in (-8.6, -6.4, -4.2, -2.0, 0.2, 2.4, 4.6, 6.8, 8.7):  # log supports, thicker
            FR.col(B, u, 0.18, 0.28, 2.95, 0.21, "accent")
        FR.slab(B, -9.0, 9.0, 0.02, 0.34, 1.02, 1.20, "accent")  # unpeeled-log top rail
        FR.slab(B, -9.0, 9.0, 0.02, 0.34, 0.34, 0.50, "accent")  # bottom rail
        for u in [x*0.9-8.55 for x in range(20)]:               # log balusters
            if abs(u) > 1.15: FR.col(B, u, 0.18, 0.42, 1.08, 0.055, "accent")
        FR.slab(B, -1.18, 1.18, -0.02, 0.10, 0.30, 1.24, "trim")  # M backing panel (contrast)
        for (u0, h0, u1, h1) in [(-0.92, 0.36, -0.92, 1.14), (-0.92, 1.14, 0.0, 0.62),
                                 (0.0, 0.62, 0.92, 1.14), (0.92, 1.14, 0.92, 0.36)]:  # central log 'M', enlarged
            FR.quad3(B, [(u0-0.11, -0.04, h0), (u0+0.11, -0.04, h0),
                         (u1+0.11, -0.04, h1), (u1-0.11, -0.04, h1)], "accent")
        FR.box_at(B, 8.05, 1.05, 1.55, 1.55, 0, 5.35, "trim")   # massive stone chimney thru porch roof, N end
        FR.box_at(B, 8.05, 1.05, 1.85, 1.85, 5.18, 5.48, "accent")
        for h in (1.3, 2.6, 3.9): FR.box_at(B, 8.05, 1.05, 1.62, 1.62, h, h+0.16, "accent")  # stone courses
        e5 = FR.seg(-9, 2.3, 9, 2.3)                            # board-and-batten + 6-light sash rhythm
        for i in range(19):
            B.poly(e5[0], e5[1], i/18, 0.10, [(-.5, 0.3), (.5, 0.3), (.5, 4.05), (-.5, 4.05)], "accent", 0.06)
        for t in (0.14, 0.30, 0.62, 0.78): B.rect(e5[0], e5[1], t, 1.25, 1.20, 2.85, mullions=3)
        FR.band(B, -9, 9, 2.3, 9.9, 0.0, 0.42, "trim", 0.08)    # log-pier/stone foundation band
    if stage >= 3:
        # log letter "M" at railing centre: four slanted log pieces
        for (u0, h0, u1, h1) in [(-0.85, 0.42, -0.85, 0.95), (-0.85, 0.95, 0.0, 0.55),
                                 (0.0, 0.55, 0.85, 0.95), (0.85, 0.95, 0.85, 0.42)]:
            FR.quad3(B, [(u0-0.07, 0.25, h0), (u0+0.07, 0.25, h0),
                         (u1+0.07, 0.25, h1), (u1-0.07, 0.25, h1)], "accent")
        for u in (-8, -5, -2, 1, 4, 7):                       # log pier foundation hints
            FR.col(B, u, 2.5, -0.55, 0.05, 0.17, "accent")
            FR.col(B, u, 9.7, -0.55, 0.05, 0.17, "accent")
        FR.band(B, -9, 9, 2.3, 9.9, EAVE_H-0.22, EAVE_H, "accent", 0.05)  # eave trim board

    if stage >= 6:  # ROUND 6: panelized planes + porch/M/chimney at readable
        # scale on every elevation (re-judge: porch/M/chimney not legible).
        s6 = FR.seg(-9, 9.9, -9, 2.3)  # south gable end: battens + window + vent
        for i in range(14):
            B.poly(s6[0], s6[1], i/13, 0.11,
                   [(-.5, 0.25), (.5, 0.25), (.5, 4.1), (-.5, 4.1)], "accent", 0.07)
        B.rect(s6[0], s6[1], 0.38, 1.35, 1.15, 2.95, mullions=3)
        B.door(s6[0], s6[1], 0.72, 1.05, 0.05, 2.5, transom=False)
        if stage == 6: B.disc(s6[0], s6[1], 0.5, 0.85, 4.95, "accent", 0.10, ring=True, seg=12)  # vent removed round 7 (undocumented)
        w6 = FR.seg(9, 9.9, -9, 9.9)  # west rear: battens + sash rhythm
        for i in range(25):
            B.poly(w6[0], w6[1], i/24, 0.11,
                   [(-.5, 0.25), (.5, 0.25), (.5, 4.1), (-.5, 4.1)], "accent", 0.07)
        for t in (0.18, 0.38, 0.58, 0.78):
            B.rect(w6[0], w6[1], t, 1.35, 1.15, 2.95, mullions=3)
        n6 = FR.seg(9, 2.3, 9, 11.4)  # north plate glass, bolder
        B.rect(n6[0], n6[1], 0.45, 3.1, 0.95, 3.25, mullions=4)
        e6 = FR.seg(-9, 2.3, 9, 2.3)  # east wall sash behind porch, bolder
        for t in (0.14, 0.30, 0.62, 0.78):
            B.rect(e6[0], e6[1], t, 1.45, 1.1, 3.0, mullions=3)
        for u in (-8.6, -6.4, -4.2, -2.0, 0.2, 2.4, 4.6, 6.8, 8.7):
            FR.col(B, u, 0.18, 0.28, 3.0, 0.27, "accent")  # log supports, thick
            FR.box_at(B, u, -0.35, 0.22, 0.85, 2.55, 2.95, "accent")  # rafter tails
        FR.slab(B, -9.4, 9.4, -0.72, -0.42, 2.78, 3.14, "accent")  # porch fascia, bold
        FR.slab(B, -9.0, 9.0, -0.02, 0.36, 1.0, 1.26, "accent")  # top rail, thick log
        for u in [x*0.9-8.55 for x in range(20)]:
            if abs(u) > 1.45: FR.col(B, u, 0.16, 0.42, 1.12, 0.085, "accent")
        FR.slab(B, -1.5, 1.5, -0.10, 0.06, 0.26, 1.38, "trim")  # M backing, enlarged
        for (u0, h0, u1, h1) in [(-1.18, 0.34, -1.18, 1.3), (-1.18, 1.3, 0.0, 0.66),
                                 (0.0, 0.66, 1.18, 1.3), (1.18, 1.3, 1.18, 0.34)]:
            FR.quad3(B, [(u0-0.15, -0.13, h0), (u0+0.15, -0.13, h0),
                         (u1+0.15, -0.13, h1), (u1-0.15, -0.13, h1)], "accent")
        for i in range(3):  # porch steps at centre
            FR.slab(B, -1.1, 1.1, -1.25+i*0.32, -0.35, 0, 0.10+i*0.09, "trim")
        for k in range(8):  # stone chimney coursing, alternating tone
            FR.box_at(B, 8.05, 1.05, 1.66, 1.66, 0.35+k*0.62, 0.52+k*0.62,
                      "accent" if k % 2 else "trim")
        FR.box_at(B, 8.05, 1.05, 1.95, 1.95, 5.3, 5.62, "trim")  # chimney cap
        FR.slab(B, -9.3, 9.3, 5.92, 6.28, RIDGE-0.08, RIDGE+0.14, "accent")  # ridge cap
        for i in range(13):  # rolled-asphalt seams down both main slopes
            u = -8.4+i*1.4
            FR.quad3(B, [(u-0.05, 2.05, EAVE_H+0.03), (u+0.05, 2.05, EAVE_H+0.03),
                         (u+0.05, 6.1, RIDGE+0.03), (u-0.05, 6.1, RIDGE+0.03)], "accent")
            FR.quad3(B, [(u+0.05, 10.15, EAVE_H+0.03), (u-0.05, 10.15, EAVE_H+0.03),
                         (u-0.05, 6.1, RIDGE+0.03), (u+0.05, 6.1, RIDGE+0.03)], "accent")
        FR.band(B, -9, 9, 2.3, 9.9, EAVE_H-0.3, EAVE_H-0.02, "accent", 0.09)  # eave board
        for u in (-8, -5, -2, 1, 4, 7):  # stone/log piers, visible south+east
            FR.col(B, u, 2.45, -0.5, 0.3, 0.24, "trim")
    if stage >= 7:  # ROUND 7: separate porch from main roof, end-porch read,
        # chimney above ridge, remove undocumented vent (judge round 6).
        # Porch roof re-clad dark log-brown (distinct from green main roof)
        # with cream fascia: the two roof planes no longer merge.
        for i in range(9):  # solid segmented porch-roof deck (covers green shed)
            u0 = -9.3 + i*2.07
            FR.slab(B, u0, u0+2.02, -0.68, 0.45, 2.92, 3.30, "accent")
            FR.slab(B, u0, u0+2.02, 0.45, 1.55, 2.92, 3.68, "accent")
            FR.slab(B, u0, u0+2.02, 1.55, 2.68, 2.92, 4.06, "accent")
        FR.slab(B, -9.45, 9.45, -0.78, -0.50, 2.86, 3.22, "trim")  # porch fascia, cream
        FR.slab(B, -9.35, 9.35, 2.28, 2.62, 3.92, 4.24, "trim")   # main-roof eave board, cream break
        for u in (-8.6, -6.4, -4.2, -2.0, 0.2, 2.4, 4.6, 6.8, 8.7):
            FR.col(B, u, 0.10, 0.20, 3.05, 0.30, "accent")        # log supports, full round read
            FR.box_at(B, u, -0.30, 0.30, 1.0, 2.62, 3.02, "trim") # rafter tails under fascia
        # South + north porch END railings: porch reads as a porch in
        # isometric/end views, not a fence line edge-on.
        for ue in (-9.05, 9.05):
            FR.slab(B, ue-0.16, ue+0.16, -0.30, 2.45, 1.02, 1.30, "accent")  # end top rail
            FR.slab(B, ue-0.16, ue+0.16, -0.30, 2.45, 0.34, 0.56, "accent")
            for v in (0.15, 0.75, 1.35, 1.95):
                FR.col(B, ue, v, 0.28, 1.12, 0.10, "accent")
            FR.col(B, ue, -0.25, 0.20, 3.05, 0.30, "accent")      # corner log post
        # Central log 'M' at full bay width on cream backing, thicker logs
        FR.slab(B, -1.95, 1.95, -0.16, 0.02, 0.22, 1.52, "trim")
        for (u0, h0, u1, h1) in [(-1.55, 0.34, -1.55, 1.40), (-1.55, 1.40, 0.0, 0.72),
                                 (0.0, 0.72, 1.55, 1.40), (1.55, 1.40, 1.55, 0.34)]:
            FR.quad3(B, [(u0-0.20, -0.20, h0), (u0+0.20, -0.20, h0),
                         (u1+0.20, -0.20, h1), (u1-0.20, -0.20, h1)], "accent")
        FR.slab(B, -9.0, 9.0, -0.10, 0.30, 1.04, 1.32, "accent")  # top rail, thick log
        # Massive stone chimney rebuilt larger, rising ABOVE the ridge so it
        # reads through/behind the porch roof at the north end.
        FR.box_at(B, 8.05, 1.05, 1.95, 1.95, 0, 6.05, "trim")
        for k in range(9):
            FR.box_at(B, 8.05, 1.05, 2.08, 2.08, 0.45+k*0.62, 0.64+k*0.62,
                      "accent" if k % 2 else "trim")
        FR.box_at(B, 8.05, 1.05, 2.35, 2.35, 5.95, 6.30, "accent")  # cap
        FR.box_at(B, 8.05, 1.05, 1.10, 1.10, 6.28, 6.52, "trim")    # flue
        # South gable: cover undocumented round vent with wall panel;
        # paired sash + door with cream frames (sparse-openings fix).
        FR.slab(B, -9.24, -8.96, 2.3, 9.9, 0, 4.21, "wall")  # south gable reskin (covers vent/batten clutter)
        s7 = FR.seg(-9.24, 9.9, -9.24, 2.3)
        for i in range(13):
            B.poly(s7[0], s7[1], i/12, 0.11, [(-.5, 0.25), (.5, 0.25), (.5, 4.1), (-.5, 4.1)], "accent", 0.07)
        for t in (0.26, 0.52):
            B.rect(s7[0], s7[1], t, 1.45, 1.05, 3.05, mullions=3)
        B.door(s7[0], s7[1], 0.80, 1.15, 0.05, 2.60, transom=False)
        # East wall behind porch: full 6-light sash rhythm + plate glass N
        e7 = FR.seg(-9, 2.3, 9, 2.3)
        for t in (0.10, 0.24, 0.38, 0.62, 0.76, 0.90):
            B.rect(e7[0], e7[1], t, 1.50, 1.05, 3.05, mullions=3)
        B.door(e7[0], e7[1], 0.50, 1.20, 0.05, 2.65, transom=False)
        n7 = FR.seg(9, 2.3, 9, 11.4)
        B.rect(n7[0], n7[1], 0.45, 3.4, 0.85, 3.35, mullions=4)
        # Porch deck edge + centre steps in cream, foundation piers south
        FR.slab(B, -9.3, 9.3, -0.55, -0.25, 0.0, 0.34, "trim")
        for i in range(3):
            FR.slab(B, -1.35, 1.35, -1.55+i*0.38, -0.45, 0, 0.12+i*0.10, "trim")
        for v in (3.2, 5.2, 7.2, 9.2):
            FR.box_at(B, -9.05, v, 0.42, 0.42, -0.45, 0.28, "accent")
    if stage >= 8:  # ROUND 8 (judge r7: porch/M illegible, roof dominates,
        # chimney pale striped stack). Porch rebuilt as one clean sloped
        # shed deck (segmented bays, cream fascia) over the stepped stage-7
        # boxes; M inverted to cream logs on dark backing, proud of the
        # railing; chimney reskinned solid stone with sparse joints.
        for i in range(9):  # sloped porch shed roof, bay-segmented
            u0 = -9.3 + i*2.07
            FR.quad3(B, [(u0, -0.72, 3.02), (u0+2.0, -0.72, 3.02),
                         (u0+2.0, 2.55, 3.92), (u0, 2.55, 3.92)], "roof")
            FR.quad3(B, [(u0+1.96, -0.72, 3.04), (u0+2.04, -0.72, 3.04),
                         (u0+2.04, 2.55, 3.94), (u0+1.96, 2.55, 3.94)], "accent")
        FR.slab(B, -9.5, 9.5, -0.86, -0.62, 2.82, 3.18, "trim")  # fascia
        for u in (-8.6, -6.4, -4.2, -2.0, 0.2, 2.4, 4.6, 6.8, 8.7):
            FR.col(B, u, -0.05, 0.18, 3.0, 0.32, "accent")        # log posts, proud
            FR.col(B, u, -0.05, 2.52, 2.82, 0.40, "trim")         # log collar/capital
            FR.col(B, u, -0.05, 0.18, 0.48, 0.40, "trim")         # log base collar
        # railing: cream top/bottom rails, dark balusters, M centrepiece
        FR.slab(B, -9.1, 9.1, -0.22, 0.06, 1.10, 1.38, "trim")
        FR.slab(B, -9.1, 9.1, -0.22, 0.06, 0.30, 0.54, "trim")
        for u in [x*0.9-8.55 for x in range(20)]:
            if abs(u) > 2.05: FR.col(B, u, -0.08, 0.50, 1.16, 0.10, "accent")
        FR.slab(B, -2.05, 2.05, -0.30, -0.10, 0.18, 1.66, "accent")  # M backing, dark
        for (u0, h0, u1, h1) in [(-1.62, 0.36, -1.62, 1.48), (-1.62, 1.48, 0.0, 0.78),
                                 (0.0, 0.78, 1.62, 1.48), (1.62, 1.48, 1.62, 0.36)]:
            FR.quad3(B, [(u0-0.23, -0.36, h0), (u0+0.23, -0.36, h0),
                         (u1+0.23, -0.36, h1), (u1-0.23, -0.36, h1)], "trim")  # cream log M
        # porch END railings with diagonal log cross (reads in end view)
        for ue in (-9.18, 9.18):
            FR.slab(B, ue-0.14, ue+0.14, -0.35, 2.5, 1.10, 1.38, "trim")
            for (v0, h0, v1, h1) in [(0.0, 0.4, 2.2, 1.15), (0.0, 1.15, 2.2, 0.4)]:
                FR.quad3(B, [(ue, v0, h0-0.09), (ue, v0, h0+0.09),
                             (ue, v1, h1+0.09), (ue, v1, h1-0.09)], "accent")
            FR.col(B, ue, -0.30, 0.15, 3.05, 0.34, "accent")
        # chimney: solid stone reskin, 3 sparse joints, dark cap/flue
        FR.box_at(B, 8.05, 1.05, 2.22, 2.22, 0, 6.12, "trim")
        for h in (1.55, 3.15, 4.75):
            FR.box_at(B, 8.05, 1.05, 2.30, 2.30, h, h+0.14, "accent")
        FR.box_at(B, 8.05, 1.05, 2.55, 2.55, 6.05, 6.38, "accent")
        FR.box_at(B, 8.05, 1.05, 1.15, 1.15, 6.35, 6.62, "accent")
        # main roof: horizontal rolled seams break both green planes
        for k in range(4):
            v = 3.15+k*0.82; h = EAVE_H+0.10+k*0.33
            FR.quad3(B, [(-9.25, v, h), (9.25, v, h),
                         (9.25, v+0.16, h+0.07), (-9.25, v+0.16, h+0.07)], "accent")
            v2 = 9.05-k*0.82
            FR.quad3(B, [(9.25, v2, h), (-9.25, v2, h),
                         (-9.25, v2-0.16, h+0.07), (9.25, v2-0.16, h+0.07)], "accent")
        FR.slab(B, -9.35, 9.35, 5.90, 6.30, RIDGE-0.05, RIDGE+0.18, "trim")  # ridge cap, cream
    return B

if __name__ == '__main__':
    main()
