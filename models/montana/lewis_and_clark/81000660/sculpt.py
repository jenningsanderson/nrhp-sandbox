#!/usr/bin/env python3
"""Bespoke rebuild: Montana State Capitol (81000660) — landmark, extra care.
Evidence (index + old docstring): Neoclassical sandstone, 1909 granite
wings, five blocks, wings 90ft, copper dome 160ft, north Ionic portico +
35ft stair, semicircular radiating window, oeils-de-boeuf, rusticated
ground floor, pavilion colonnades on 1909 wings, platform pediments,
half-domes, Liberty statue, rear pediment + glass foyer. Text says five
portico columns, photos show four freestanding — modelled four, flagged.
Frame: u east, v north (footprint is near axis-aligned, x -64..64)."""
import json, math, struct, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
REPO = next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(REPO/"pipeline")); sys.path.insert(0, str(REPO/"pipeline/manual"))
from sculpt_lib import Frame, install_panelization, ModelSpec, write_model, run_frame_stages
import footprints
FOOTPRINTS=[
 {'gersId':'cebd2e6b-4ecf-428c-ad83-4131d3daec4a','version':1,
  'outline':[[-112.01899,46.5858394],[-112.0192656,46.5858375],[-112.0192611,46.5855189],[-112.0189804,46.5855208],[-112.0189823,46.5856527],[-112.0189146,46.5856531],[-112.0189144,46.5856399],[-112.0187528,46.585641],[-112.0187531,46.5856625],[-112.0186805,46.5856629],[-112.0185699,46.5856636],[-112.0185686,46.5855651],[-112.0185039,46.5855655],[-112.0185037,46.5855541],[-112.0184608,46.5855544],[-112.0184606,46.5855373],[-112.0183822,46.5855378],[-112.0183824,46.5855532],[-112.0183432,46.5855535],[-112.0183434,46.585568],[-112.0182777,46.5855684],[-112.018279,46.585667],[-112.0180928,46.5856682],[-112.0180926,46.5856461],[-112.0179344,46.5856471],[-112.0179346,46.585658],[-112.0178605,46.5856585],[-112.0178593,46.5855691],[-112.0178588,46.5855315],[-112.017588,46.5855333],[-112.0175923,46.5858483],[-112.0178657,46.5858466],[-112.0178653,46.5858185],[-112.0178985,46.5858183],[-112.0179361,46.585818],[-112.0179372,46.5858926],[-112.0180967,46.5858916],[-112.0180964,46.5858687],[-112.0182832,46.5858675],[-112.0182838,46.5859097],[-112.0183503,46.5859093],[-112.0183505,46.5859254],[-112.0184179,46.585925],[-112.018507,46.5859244],[-112.0185067,46.585908],[-112.0185719,46.5859076],[-112.0185713,46.5858646],[-112.0187603,46.5858633],[-112.0187606,46.5858853],[-112.0189037,46.5858843],[-112.0189027,46.5858103],[-112.0189518,46.58581],[-112.0189896,46.5858097],[-112.01899,46.5858394]]},
]
footprints.use(FOOTPRINTS)
import build_nrhp_models as bm
from manual_lib import Builder, plain_texture, P
from render_gltf_png import render
REF, GERS, NAME = "81000660", "cebd2e6b-4ecf-428c-ad83-4131d3daec4a", "Montana State Capitol Building"
WALL, ROOF, ACCENT, TEXTURE = [0.78, 0.7, 0.58, 1], [0.34, 0.32, 0.3, 1], [0.3, 0.55, 0.5, 1], "ashlar"
EAVE, TOTAL = 20.5, 48.77
NOTE = "NRHP heights: wings 90ft=27.43m, copper dome 160ft=48.77m. Eave 20.5m wing cornice by proportion."
ANCHOR = (-112.01842927222222, 46.585727311111114)  # verified sculpt origin, county index.yaml anchor

PANEL = [False, 3.2]  # stage 6: panelize large planes (<=3.2 m panels). The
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
    [-42.899, 12.39], [-63.985, 12.18], [-63.64, -23.038], [-42.165, -22.828],
    [-42.31, -8.248], [-37.131, -8.203], [-37.116, -9.662], [-24.752, -9.541],
    [-24.775, -7.164], [-19.221, -7.12], [-10.759, -7.043], [-10.66, -17.931],
    [-5.71, -17.887], [-5.694, -19.147], [-2.412, -19.114], [-2.397, -21.004],
    [3.601, -20.949], [3.586, -19.246], [6.585, -19.213], [6.57, -17.61],
    [11.596, -17.566], [11.497, -6.667], [25.742, -6.534], [25.758, -8.977],
    [37.861, -8.867], [37.846, -7.662], [43.515, -7.606], [43.607, -17.489],
    [43.645, -21.645], [64.363, -21.446], [64.034, 13.374], [43.117, 13.186],
    [43.148, 10.08], [40.608, 10.058], [37.731, 10.025], [37.647, 18.271],
    [25.444, 18.16], [25.467, 15.629], [11.176, 15.496], [11.13, 20.161],
    [6.042, 20.117], [6.027, 21.897], [0.87, 21.853], [-5.947, 21.786],
    [-5.924, 19.973], [-10.912, 19.929], [-10.866, 15.176], [-25.326, 15.032],
    [-25.349, 17.464], [-36.297, 17.354], [-36.22, 9.174], [-39.977, 9.14],
    [-42.869, 9.107],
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
    run_frame_stages(REF, NAME, HERE, (1, 2, 3, 5, 6, 7, 8), 8, build,
                     write_candidate, render, panel=PANEL, panel_stage=6, argv_stages=True)

FR = Frame(0, 0, 0.0, panel=PANEL)
WING_EAVE, WING_TOP = 20.5, 27.43

def windows(B, seg, ts, floors):
    for t in ts:
        for (h0, h1, arch) in floors:
            if arch: B.arch(seg[0], seg[1], t, 1.5, h0, h1, keystone=True)
            else: B.rect(seg[0], seg[1], t, 1.5, h0, h1, mullions=2)

FLOORS = [(1.6, 4.6, True), (7.2, 11.2, False), (13.4, 17.4, False)]

def wing(B, stage, x0, x1):
    FR.walls(B, x0, x1, -22, 13, WING_EAVE)
    if stage >= 5:  # ROUND 5: FLAT parapet roof (was pitched/hipped)
        for i in range(4):  # subdivided flat deck panels
            for j in range(5):
                FR.slab(B, x0+i*(x1-x0)/4, x0+(i+1)*(x1-x0)/4, -22+j*7, -22+(j+1)*7,
                        WING_EAVE-0.25, WING_EAVE+0.12, "roof")
        FR.band(B, x0, x1, -22, 13, WING_EAVE-0.15, WING_EAVE+0.95, "trim", 0.22)  # parapet/entablature
    else:
        FR.hip(B, x0, x1, -22, 13, WING_EAVE, WING_TOP, 9.0)
    if 2 <= stage < 7:
        ts = [i/6 for i in range(1, 6)]
        windows(B, FR.seg(x0, 13, x1, 13), ts, FLOORS)          # north
        windows(B, FR.seg(x1, -22, x0, -22), ts, FLOORS)        # south
        xe = x1 if x1 > 0 else x0
        windows(B, FR.seg(xe, -22, xe, 13), [i/7 for i in range(1, 7)], FLOORS)
    if stage >= 3:
        FR.band(B, x0, x1, -22, 13, 0, 5.6, "trim", 0.10)       # rusticated ground floor
        FR.band(B, x0, x1, -22, 13, 5.6, 6.15, "trim", 0.16)    # string course
        FR.band(B, x0, x1, -22, 13, 19.3, 20.5, "trim", 0.18)   # entablature/cornice
        # pavilion colonnade + platform pediment on north face
        cx = (x0+x1)/2
        for dx in (-6.6, -3.3, 0, 3.3, 6.6):
            FR.col(B, cx+dx, 14.1, 5.6, 18.6, 0.42)
        FR.slab(B, cx-8.6, cx+8.6, 13, 14.9, 18.6, 19.5, "trim")
        FR.tri(B, (cx-8.6, 14.9, 19.5), (cx+8.6, 14.9, 19.5), (cx, 14.9, 22.3), "wall")
        FR.quad3(B, [(cx-8.6, 14.9, 19.5), (cx, 14.9, 22.3), (cx, 13, 21.2), (cx-8.6, 13, 19.5)])
        FR.quad3(B, [(cx, 14.9, 22.3), (cx+8.6, 14.9, 19.5), (cx+8.6, 13, 19.5), (cx, 13, 21.2)])

def build(stage):
    B = Builder(footprint_pts()); B.c = (0, 0)
    # stage 1: five-block massing + dome silhouette
    wing(B, stage, -64, -36); wing(B, stage, 36, 64)
    FR.walls(B, -36, 36, -8, 16, 22.0)                          # central block
    if stage >= 5:  # ROUND 5: central FLAT parapet roof around dome drum
        for i in range(8):
            for j in range(3):
                FR.slab(B, -36+i*9, -36+(i+1)*9, -8+j*8, -8+(j+1)*8, 21.75, 22.12, "roof")
        FR.band(B, -36, 36, -8, 16, 21.85, 22.95, "trim", 0.22)
    else:
        FR.hip(B, -36, 36, -8, 16, 22.0, 26.0, 10.0)
    FR.walls(B, -36, -24, -10, 15, 20.5); FR.walls(B, 24, 36, -10, 15, 20.5)  # links
    B.g.cylinder("wall", [0, 24.5, -4], 9.2, 7.5, segments=28)  # dome drum
    B.g.sphere("accent", [0, 32.0, -4], 8.6, y_scale=0.92, segments=28, rings=14)  # copper dome
    B.g.cylinder("trim", [0, 39.2, -4], 2.3, 3.4, segments=16)  # lantern
    B.g.sphere("accent", [0, 42.4, -4], 2.5, y_scale=0.8, segments=16, rings=8)
    if stage >= 2:
        # north portico: four freestanding Ionic columns (photos) + pediment
        for dx in (-7.5, -2.5, 2.5, 7.5):
            FR.col(B, dx, 20.6, 4.2, 19.4, 0.55)
        FR.slab(B, -11, 11, 15.5, 22.0, 19.4, 20.6, "trim")     # entablature
        FR.tri(B, (-11, 22.0, 20.6), (11, 22.0, 20.6), (0, 22.0, 24.6), "wall")  # pediment
        FR.quad3(B, [(-11, 22.0, 20.6), (0, 22.0, 24.6), (0, 15.5, 23.4), (-11, 15.5, 20.6)])
        FR.quad3(B, [(0, 22.0, 24.6), (11, 22.0, 20.6), (11, 15.5, 20.6), (0, 15.5, 23.4)])
        s = FR.seg(-11, 22.0, 11, 22.0)
        B.disc(s[0], s[1], 0.5, 4.6, 21.9, "accent", 0.10, ring=True, seg=20)  # radiating window
        FR.slab(B, -11, 11, 15.5, 22.0, 0, 4.2, "trim")         # portico podium
        B.steps(*FR.seg(-11, 22.0, 11, 22.0), 0.5, w=17.0, top=4.2, n=7)  # 35ft stair (approx)
        ent = FR.seg(-11, 16, 11, 16)
        B.door(ent[0], ent[1], 0.5, 3.4, 4.2, 9.6, double=True, transom=False)
        if stage < 7:
            windows(B, FR.seg(-36, 16, -12, 16), [0.2, 0.5, 0.8], FLOORS)
            windows(B, FR.seg(12, 16, 36, 16), [0.2, 0.5, 0.8], FLOORS)
            windows(B, FR.seg(36, -8, -36, -8), [i/9 for i in range(1, 9)], FLOORS[:2])
        # rear glass foyer + pediment
        if stage < 5: FR.slab(B, -5, 5, -16.5, -8, 0, 7.0, "accent")  # ROUND5: detached teal solid DELETED
        FR.tri(B, (-8, -10.5, 18.5), (8, -10.5, 18.5), (0, -10.5, 21.8), "wall")
        FR.slab(B, -8, 8, -11, -8, 17.6, 18.5, "trim")
    if stage >= 3:
        FR.band(B, -36, 36, -8, 16, 0, 5.6, "trim", 0.10)
        FR.band(B, -36, 36, -8, 16, 20.8, 22.0, "trim", 0.18)
        n = FR.seg(-36, 16, 36, 16)
        for t in (0.14, 0.30, 0.70, 0.86):                      # oeils-de-boeuf
            B.disc(n[0], n[1], t, 1.7, 19.0, "accent", 0.10, ring=True, seg=14)
        if stage < 5:  # ROUND5: spurious small/half domes DELETED
            for dx in (-30, 30):
                B.g.sphere("accent", [dx, 20.6, -2], 4.6, y_scale=0.62, segments=20, rings=10)
        for i in range(12):                                     # drum colonnade
            a = 2*math.pi*i/12
            B.column(9.55*math.cos(a), 4+9.55*math.sin(a), 25.2, 31.6, 0.30)
        B.g.cylinder("trim", [0, 31.6, -4], 9.9, 0.9, segments=28)  # drum entablature ring
        # Liberty statue to 48.77m (nomination: "dome is topped by a bronze
        # statue of liberty"; Photos #1 human silhouette, not a spire)
        if stage >= 8:  # ROUND 8: Liberty figure silhouette, readable scale
            B.g.cylinder("trim", [0, 44.2, -4], 0.85, 0.5, segments=12)
            B.g.cone("accent", [0, 44.7, -4], 0.95, 2.3, segments=12)      # robe
            B.g.cylinder("accent", [0, 46.7, -4], 0.38, 0.95, segments=10)  # torso
            B.g.sphere("accent", [0, 47.85, -4], 0.36, segments=10, rings=6)  # head
            B.g.cylinder("accent", [0.62, 47.0, -4], 0.11, 1.3, segments=6)  # raised arm
            B.g.cone("accent", [0.62, 48.3, -4], 0.24, 0.47, segments=8)      # torch to 48.77
            B.g.cylinder("accent", [-0.55, 46.8, -4], 0.10, 0.9, segments=6)  # lowered arm
        elif stage >= 7:
            B.g.cylinder("trim", [0, 44.2, -4], 0.72, 0.55, segments=12)   # pedestal
            B.g.cone("accent", [0, 44.75, -4], 0.78, 2.15, segments=12)    # robed figure
            B.g.cylinder("accent", [0, 46.55, -4], 0.30, 0.85, segments=10)  # torso
            B.g.sphere("accent", [0, 47.62, -4], 0.30, segments=10, rings=6)  # head
            B.g.cylinder("accent", [0.52, 46.9, -4], 0.09, 1.15, segments=6)  # raised arm/torch
            B.g.cone("accent", [0.52, 48.05, -4], 0.20, 0.72, segments=8)     # torch flame to 48.77
        else:
            B.g.cylinder("accent", [0, 44.2, -4], 0.55, 2.6, segments=10)
            B.g.cone("accent", [0, 46.6, -4], 0.85, 2.17, segments=10)
    if stage >= 5:  # ROUND 5 sculptor (Capitol priority): continuous colonnades + portico + rusticated base
        for (x0, x1) in ((-64, -36), (36, 64)):                 # wing colonnades, N + S, continuous
            for v, sgn in ((13.9, 1), (-22.9, -1)):
                for i in range(9):
                    x = x0 + 2.2 + i*(x1-x0-4.4)/8
                    FR.col(B, x, v, 5.6, 19.3, 0.46, "trim")
                FR.slab(B, x0+0.6, x1-0.6, min(v, v+sgn*1.1), max(v, v+sgn*1.1), 19.3, 20.55, "trim")  # entablature
                FR.slab(B, x0+0.6, x1-0.6, min(v, v+sgn*1.1), max(v, v+sgn*1.1), 5.15, 5.75, "trim")    # podium/string
            for h in (1.4, 2.8, 4.2):                           # rusticated ground floor courses
                FR.band(B, x0, x1, -22, 13, h, h+0.34, "accent", 0.13)
            if stage < 7:
                windows(B, FR.seg(x0, 13, x1, 13), [i/9 for i in range(1, 9)], [(7.0, 11.4, False), (13.2, 17.8, False)])
                windows(B, FR.seg(x1, -22, x0, -22), [i/9 for i in range(1, 9)], [(7.0, 11.4, False), (13.2, 17.8, False)])
        for dx in (-7.5, -2.5, 2.5, 7.5):                       # central portico columns, strengthened
            FR.col(B, dx, 20.6, 4.2, 19.4, 0.68, "trim")
        FR.slab(B, -11.6, 11.6, 15.2, 22.3, 19.4, 20.9, "trim")  # portico entablature
        for h in (1.4, 2.8, 4.2): FR.band(B, -36, 36, -8, 16, h, h+0.34, "accent", 0.13)  # rusticated base, central
        if stage < 7:
            for x in range(-33, 34, 6):                         # central south bay rhythm (was teal slits)
                if abs(x) > 8: windows(B, FR.seg(x-2.4, -8, x+2.4, -8), [0.5], [(7.0, 11.4, False), (13.2, 17.8, False)])

    if stage >= 6:  # ROUND 6: panelized planes + south/east bay rhythm at
        # readable scale (re-judge: colonnade fragmentary, windows teal slits).
        # Central south facade: pilasters + tall windows, 3 floors, 11 bays.
        for x in range(-30, 31, 6):
            FR.box_at(B, x+3, -8.18, 0.75, 0.4, 5.6, 19.3, "trim")  # pilaster
            if stage == 6:
                seg = FR.seg(x-2.6, -8, x+2.6, -8)
                B.arch(seg[0], seg[1], 0.5, 2.0, 1.7, 5.0, keystone=True)
                B.rect(seg[0], seg[1], 0.5, 2.2, 7.0, 11.6, mullions=3)
                B.rect(seg[0], seg[1], 0.5, 2.2, 13.4, 18.0, mullions=3)
        for (x0, x1) in ((-64, -36), (36, 64)):  # wings: south + end bays
            cx = (x0+x1)/2
            if stage == 6:
                for i in range(8):  # tall windows between south colonnade columns
                    x = x0+3.9+i*(x1-x0-7.8)/7
                    seg = FR.seg(x-1.7, -22, x+1.7, -22)
                    B.arch(seg[0], seg[1], 0.5, 1.7, 1.6, 4.9, keystone=True)
                    B.rect(seg[0], seg[1], 0.5, 1.9, 7.0, 11.6, mullions=2)
                    B.rect(seg[0], seg[1], 0.5, 1.9, 13.4, 18.0, mullions=2)
                    seg = FR.seg(x+1.7, 13, x-1.7, 13)  # north wing bays too
                    B.rect(seg[0], seg[1], 0.5, 1.9, 7.0, 11.6, mullions=2)
                    B.rect(seg[0], seg[1], 0.5, 1.9, 13.4, 18.0, mullions=2)
                xe = x1 if x1 > 0 else x0  # wing end elevation, 5 bays x 3 floors
                for v in (-17.5, -10.5, -3.5, 3.5, 9.5):
                    seg = FR.seg(xe, v-2.6, xe, v+2.6)
                    B.arch(seg[0], seg[1], 0.5, 1.8, 1.6, 4.9, keystone=True)
                    B.rect(seg[0], seg[1], 0.5, 2.0, 7.0, 11.6, mullions=2)
                    B.rect(seg[0], seg[1], 0.5, 2.0, 13.4, 18.0, mullions=2)
            # south pavilion pediment mirroring the north pavilion
            FR.tri(B, (cx-8.6, -23.9, 19.5), (cx+8.6, -23.9, 19.5), (cx, -23.9, 22.3), "wall")
            FR.quad3(B, [(cx-8.6, -23.9, 19.5), (cx, -23.9, 22.3), (cx, -22, 21.2), (cx-8.6, -22, 19.5)])
            FR.quad3(B, [(cx, -23.9, 22.3), (cx+8.6, -23.9, 19.5), (cx+8.6, -22, 19.5), (cx, -22, 21.2)])
            for dx in (-6.6, -3.3, 0, 3.3, 6.6):  # south pavilion columns, thicker
                FR.col(B, cx+dx, -23.1, 5.6, 18.6, 0.52)
            for v in (13.9, -22.9):  # continuous colonnade columns, thicker + capitals
                for i in range(9):
                    x = x0+2.2+i*(x1-x0-4.4)/8
                    FR.col(B, x, v, 5.6, 19.3, 0.58)
                    FR.box_at(B, x, v, 1.5, 1.5, 18.55, 19.35, "trim")
        for h in (1.4, 2.8, 4.2):  # rustication in stone trim (covers teal bands)
            FR.band(B, -64, -36, -22, 13, h, h+0.4, "trim", 0.17)
            FR.band(B, 36, 64, -22, 13, h, h+0.4, "trim", 0.17)
            FR.band(B, -36, 36, -8, 16, h, h+0.4, "trim", 0.17)
        FR.band(B, -36, 36, -8, 16, 18.55, 19.35, "trim", 0.24)  # dentil/entablature, central
        for dx in (-7.5, -2.5, 2.5, 7.5):  # north portico columns + capitals
            FR.col(B, dx, 20.6, 4.2, 19.4, 0.78)
            FR.box_at(B, dx, 20.6, 2.0, 2.0, 18.6, 19.45, "trim")
        FR.slab(B, -11.8, -10.9, 15.5, 22.4, 0, 4.6, "trim")  # stair cheeks
        FR.slab(B, 10.9, 11.8, 15.5, 22.4, 0, 4.6, "trim")
        for i in range(12):  # drum windows between drum colonnade
            a = 2*math.pi*(i+0.5)/12
            FR.box_at(B, 9.3*math.cos(a), 4+9.3*math.sin(a), 1.5, 1.5, 26.2, 30.6, "accent")
        B.g.cylinder("trim", [0, 31.9, -4], 9.1, 0.55, segments=28)  # dome base ring
    if stage == 7:  # ROUND 7 regression/detail pass (Jennings screenshots):
        # ONE regular window system only. Stage 6 had added tall windows on
        # top of stage-2/5 windows at offset positions -> irregular
        # overlapping shapes. Nomination: "symmetrical order of protruding
        # stone frame windows"; ground floor relieving arches (1909 wings).
        # Uniform 1.5m-wide openings, aligned floors, regular bay spacing.
        reg = [(1.7, 4.9, True), (7.0, 11.6, False), (13.4, 18.0, False)]
        for x in range(-30, 31, 6):  # central south, 11 bays
            windows(B, FR.seg(x-2.6, -8, x+2.6, -8), [0.5], reg)
        for x in (-30, -24, -18, 18, 24, 30):  # central north flanking portico
            windows(B, FR.seg(x+2.6, 16, x-2.6, 16), [0.5], reg)
        for (x0, x1) in ((-64, -36), (36, 64)):
            for i in range(8):  # wing south + north, 8 regular bays
                x = x0+3.9+i*(x1-x0-7.8)/7
                windows(B, FR.seg(x-1.7, -22, x+1.7, -22), [0.5], reg)
                windows(B, FR.seg(x+1.7, 13, x-1.7, 13), [0.5], reg[1:])
            xe = x1 if x1 > 0 else x0  # wing ends, 5 regular bays
            for v in (-17.5, -10.5, -3.5, 3.5, 9.5):
                windows(B, FR.seg(xe, v-2.6, xe, v+2.6), [0.5], reg)
        # Square dome platform (nomination: "one story square platform...
        # framed by pediments on all four facades. All facades have three
        # vertical windows topped with semi-circular windows") + four copper
        # half-domes at its corners. Without the platform the half-domes
        # floated detached — regression caught in round-7 render review.
        FR.band(B, -11, 11, -7, 15, 22.0, 31.4, "wall", 0.0)
        FR.slab(B, -11.4, 11.4, -7.4, 15.4, 31.4, 31.75, "trim")
        for dx in (-5.5, 0, 5.5):  # three vertical windows, N + S facades
            windows(B, FR.seg(dx-1.6, -7, dx+1.6, -7), [0.5], [(23.2, 29.6, True)])
            windows(B, FR.seg(dx+1.6, 15, dx-1.6, 15), [0.5], [(23.2, 29.6, True)])
        for dv in (-1.5, 4, 9.5):  # E + W facades
            windows(B, FR.seg(11, dv-1.6, 11, dv+1.6), [0.5], [(23.2, 29.6, True)])
            windows(B, FR.seg(-11, dv+1.6, -11, dv-1.6), [0.5], [(23.2, 29.6, True)])
        FR.tri(B, (-11, -7.4, 31.75), (11, -7.4, 31.75), (0, -7.4, 34.6), "wall")
        FR.tri(B, (11, 15.4, 31.75), (-11, 15.4, 31.75), (0, 15.4, 34.6), "wall")
        for dx in (-10.5, 10.5):
            for dv in (-6.5, 14.5):
                B.g.sphere("accent", [dx, 31.75, -dv], 2.3, y_scale=0.55,
                           segments=16, rings=8)
    if stage >= 8:  # ROUND 8 simplification (judge: openings regressed,
        # crowded overlapping bars; half-dome saucers; Liberty spire-like).
        # Rectangular windows only, one per bay, aligned BETWEEN colonnade
        # columns (columns at x0+2.2+i*2.95; windows at midpoints), clear of
        # columns. No arches/mullion fragments on main facades.
        def rectwin(seg, h0, h1):
            B.rect(seg[0], seg[1], 0.5, 1.4, h0, h1, mullions=1)
        for x in range(-30, 31, 6):  # central south 11 bays, 3 floors
            seg = FR.seg(x-2.6, -8, x+2.6, -8)
            for h0, h1 in ((1.9, 4.9), (7.0, 11.6), (13.4, 18.0)): rectwin(seg, h0, h1)
        for x in (-30, -24, -18, 18, 24, 30):  # central north
            seg = FR.seg(x+2.6, 16, x-2.6, 16)
            for h0, h1 in ((1.9, 4.9), (7.0, 11.6), (13.4, 18.0)): rectwin(seg, h0, h1)
        for (x0, x1) in ((-64, -36), (36, 64)):
            for i in range(8):  # wing windows centred between columns
                x = x0 + 3.675 + i*2.95
                for seg in (FR.seg(x-1.475, -22, x+1.475, -22),
                            FR.seg(x+1.475, 13, x-1.475, 13)):
                    for h0, h1 in ((7.0, 11.6), (13.4, 18.0)): rectwin(seg, h0, h1)
                seg = FR.seg(x-1.475, -22, x+1.475, -22)  # ground south only
                rectwin(seg, 1.9, 4.9)
            xe = x1 if x1 > 0 else x0  # wing ends 5 bays
            for v in (-17.5, -10.5, -3.5, 3.5, 9.5):
                seg = FR.seg(xe, v-2.6, xe, v+2.6)
                for h0, h1 in ((1.9, 4.9), (7.0, 11.6), (13.4, 18.0)): rectwin(seg, h0, h1)
        # Dome platform (as round 7) + pediments all four facades in trim,
        # half-domes shrunk/tucked inside corners.
        FR.band(B, -11, 11, -7, 15, 22.0, 31.4, "wall", 0.0)
        FR.slab(B, -11.4, 11.4, -7.4, 15.4, 31.4, 31.75, "trim")
        for dx in (-5.5, 0, 5.5):
            windows(B, FR.seg(dx-1.6, -7, dx+1.6, -7), [0.5], [(23.2, 29.6, True)])
            windows(B, FR.seg(dx+1.6, 15, dx-1.6, 15), [0.5], [(23.2, 29.6, True)])
        for dv in (-1.5, 4, 9.5):
            windows(B, FR.seg(11, dv-1.6, 11, dv+1.6), [0.5], [(23.2, 29.6, True)])
            windows(B, FR.seg(-11, dv+1.6, -11, dv-1.6), [0.5], [(23.2, 29.6, True)])
        FR.tri(B, (-11, -7.4, 31.75), (11, -7.4, 31.75), (0, -7.4, 34.6), "trim")
        FR.tri(B, (11, 15.4, 31.75), (-11, 15.4, 31.75), (0, 15.4, 34.6), "trim")
        FR.tri(B, (11.4, -7, 31.75), (11.4, 15, 31.75), (11.4, 4, 34.6), "trim")
        FR.tri(B, (-11.4, 15, 31.75), (-11.4, -7, 31.75), (-11.4, 4, 34.6), "trim")
        for dx in (-9.6, 9.6):
            for dv in (-5.6, 13.6):
                B.g.sphere("accent", [dx, 31.75, -dv], 1.45, y_scale=0.72,
                           segments=14, rings=7)
    return B

if __name__ == '__main__':
    main()
