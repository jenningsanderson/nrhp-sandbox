#!/usr/bin/env python3
"""Hotel Greenfield, Greenfield (11000812), 110 E. Iowa St.
Evidence: NPS nomination Text PDF read (Sec.7 + Photos 1-5 embedded in
Text; separate Photos PDF not digitized - 150x90 placeholder PNG).
Three-story dark rough-textured brick Classical Revival hotel fronting
north on E. Iowa St just east of the square; newspaper building west,
Warren Opera House across alley further west. L-shaped plan: rectangular
core + east-end wing extending south (3 stories, same treatment),
single-story shed lounge addition behind core, shed additions behind
wing. Symmetrical north facade, centered entry with projecting
gable-roofed vestibule on two round limestone columns, raised brick
water table, cream glazed-brick parapet frieze/entablature on north+east,
diamond brick inserts above/between ground windows, denticulated belt
course at ground sill level north+east. North: 6 segmental-arch ground
windows, 7 windows/floor upper. East: 4 ground windows at front, 8/floor
upper (2 shorter bathroom windows/level). South wing wall: 3 bays,
interrupted parapet, rear chimney + downspout break; second chimney on
south core wall; west wall blank (party wall), west side of south wing
fully fenestrated with metal fire escape; sloped flat asphalt roof.
Match: index GERS 267e9160 (named 'Greenfield Oil Co.', height 4.6m,
~650m NE of the square at the erroneous NRHP point) REJECTED
wrong-building; reassigned to merged block footprint c1c2e5c0
(Warren/newspaper/hotel) and modelled in its east portion - footprint
too-big, coordinator merge required. Origin = footprint ring
vertex-mean, never the NRHP point."""
FOOTPRINTS = [{'gersId': 'c1c2e5c0-d41c-4670-88b4-3a37bb79aae0', 'version': 2,
  'outline': [[-94.4572693, 41.3049798], [-94.4575695, 41.304981],
   [-94.4575705, 41.3048537], [-94.4577021, 41.3048543],
   [-94.4577027, 41.3047808], [-94.4576201, 41.3047805],
   [-94.4576205, 41.3047349], [-94.4575646, 41.3047346],
   [-94.4575653, 41.3046553], [-94.4573226, 41.3046543],
   [-94.4573215, 41.3048002], [-94.4572706, 41.3048],
   [-94.4572693, 41.3049798]]}]
import math, sys
from pathlib import Path
REF = "11000812"; NAME = "Hotel Greenfield"
GERS = "c1c2e5c0-d41c-4670-88b4-3a37bb79aae0"
EAVE = 11.0; TOTAL = 11.55
WALL = [0.40, 0.23, 0.17, 1]; ROOF = [0.24, 0.23, 0.22, 1]
ACCENT = [0.13, 0.17, 0.21, 1]; TEXTURE = "brick"
ANCHOR = (-94.4575083, 41.3048008)
WKB = "0103000000010000000d000000bf3d74e6439d57c06678fd9309a744406a8995d1489d57c060730e9e09a744405247c7d5489d57c045c82f7205a74440e0b3bffd4a9d57c0c245387705a744409ef243004b9d57c07039a80e03a7444081dfd0a5499d57c0b1fa230c03a74440ab5e7ea7499d57c094b99e8d01a74440ab3308bd489d57c0d67a1a8b01a7444034d2f7bf489d57c0cb06e3f1fea6444030ae02c6449d57c0fb8a7fe9fea644407e9065c1449d57c03a6865b103a74440071be8eb439d57c010e9b7af03a74440bf3d74e6439d57c06678fd9309a74440"
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization
from manual_lib import Builder
install_panelization(Builder, [True, 1.2])
PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(0)

def _strips(s, seg, t, w, h0, h1, mat, off, n=4):
    a, b = s.T(*seg[0]), s.T(*seg[1])
    L = math.hypot(seg[1][0] - seg[0][0], seg[1][1] - seg[0][1]) or 1
    for i in range(n):
        tt = t + ((i + 0.5) / n - 0.5) * w / L
        s.B.poly(a, b, tt, w / n, [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)], mat, off)

def R(s, seg, t, w, h0, h1, mat="accent", arch=None, fanlight=False):
    """Regular rectangular window, proud of the wall: narrow rowlock-
    proportion surround, dark sash, meeting rail + centre mullion.
    Optional stepped rectangular arch cap (segmental/round, built from
    regular boxes only -- no bowtie shapes) and fanlight transom rail."""
    _strips(s, seg, t, w + 0.14, h0 - 0.06, h1 + 0.06, "trim", 0.06)
    _strips(s, seg, t, w, h0, h1, mat, 0.09)
    _strips(s, seg, t, w, (h0 + h1) / 2 - 0.04, (h0 + h1) / 2 + 0.04, "trim", 0.12)
    _strips(s, seg, t, 0.07, h0, h1, "trim", 0.12, n=1)
    _strips(s, seg, t, w + 0.2, h0 - 0.14, h0 - 0.04, "trim", 0.12)  # rowlock sill
    if fanlight:  # transom rail + radial-look verticals in the top light
        _strips(s, seg, t, w, h1 - 0.48, h1 - 0.4, "trim", 0.12)
        for f in (-0.25, 0.25):
            L = math.hypot(seg[1][0]-seg[0][0], seg[1][1]-seg[0][1]) or 1
            _strips(s, seg, t + f * w / L, 0.05, h1 - 0.4, h1, "trim", 0.12, n=1)
    if arch:  # stepped arch: three regular boxes, narrowing upward
        steps = ((w + 0.14, 0.0, 0.14), (w * 0.72, 0.14, 0.26), (w * 0.38, 0.26, 0.36)) \
            if arch == "segmental" else \
            ((w + 0.14, 0.0, 0.16), (w * 0.68, 0.16, 0.3), (w * 0.34, 0.3, 0.42))
        for wid, a, b in steps:
            _strips(s, seg, t, wid, h1 + 0.04 + a, h1 + 0.04 + b, "trim", 0.07)

def D(s, seg, t, w, h0, h1):
    _strips(s, seg, t, w + 0.24, h0 - 0.04, h1 + 0.1, "trim", 0.06)
    _strips(s, seg, t, w, h0, h1, "accent", 0.09)
    _strips(s, seg, t, w * 0.7, h1 - 0.55, h1 - 0.12, "trim", 0.12)  # fanlight transom
    if w > 1.3:
        _strips(s, seg, t, 0.08, h0, h1, "trim", 0.12, n=1)

def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=1.2)
    # --- massing: L-plan core (north) + east wing (south), 3 stories ---
    s.walls(0, 20, 6, 19.8, 0, EAVE)                 # core, north front v=19.8
    s.walls(12, 20, -10, 6, 0, EAVE)                 # east wing extending south
    s.roof_shed_v(0.2, 19.8, 6.2, 19.6, 10.75, 10.55, over=0.05)   # sloped flat roof
    s.roof_shed_v(12.2, 19.8, -9.8, 6.2, 10.55, 10.75, over=0.05)
    # open entry porch (no enclosing walls): gable on two free columns,
    # beams + returned eaves added with the features below
    s.roof_gable(8.4, 11.6, 19.7, 21.3, 3.78, 4.8, axis="v", over=0.18)
    s.walls(1, 11.6, -2, 6, 0, 3.1, mat="accent")    # 1-story metal lounge addition
    s.roof_shed_v(1, 11.6, -2, 6, 3.1, 3.55, over=0.18)
    s.walls(12.6, 19.4, -13, -10, 0, 2.5, mat="accent")  # metal shed additions behind wing
    s.roof_shed_v(12.6, 19.4, -13, -10, 2.5, 2.9, over=0.15)
    # --- openings and features ---
    N = ((0, 19.8), (20, 19.8)); E = ((20, -10), (20, 19.8))
    SW = ((20, -10), (12, -10)); WW = ((12, 6), (12, -10)); SC = ((12, 6), (0, 6))
    for u in (1.8, 4.6, 7.4, 12.6, 15.4, 18.2):      # 6 ground windows, centre entry
        R(s, N, u / 20, 1.15, 1.05, 3.55, arch="segmental", fanlight=True)
    for h0, h1 in ((5.05, 7.05), (8.25, 10.25)):     # 7 windows/floor upper north
        for i in range(7):
            R(s, N, (1.8 + i * 2.733) / 20, 1.05, h0, h1)
    D(s, N, 0.5, 1.7, 0.35, 3.35)                    # sole double entry + fanlight, behind open porch
    for v in (16.6, 13.6, 10.6, 7.6):                # 4 ground windows, east front
        R(s, E, (v + 10) / 29.8, 1.15, 1.05, 3.55, arch="segmental", fanlight=True)
    for v in (3.0, -0.7, -4.4, -8.1):                # wing ground windows
        R(s, E, (v + 10) / 29.8, 1.05, 1.1, 3.3, arch="segmental", fanlight=True)
    for h0, h1 in ((5.05, 7.05), (8.25, 10.25)):     # 8 windows/floor upper east
        for v in (17.8, 14.1, 10.4, 6.7, -4.4, -8.1):
            R(s, E, (v + 10) / 29.8, 1.05, h0, h1)
        for v in (3.0, -0.7):                        # shorter bathroom windows
            R(s, E, (v + 10) / 29.8, 0.85, h0 + 0.45, h1)
    for h0, h1 in ((1.1, 3.3), (5.05, 7.05), (8.25, 10.25)):  # south wing 3 bays
        for u in (13.9, 16.0, 18.1):
            R(s, SW, (20 - u) / 8, 1.05, h0, h1, arch="round")
    for h0, h1 in ((5.05, 7.05), (8.25, 10.25)):     # south core wall, fenestrated
        for u in (2.2, 5.0, 7.8, 10.4):
            R(s, SC, (12 - u) / 12, 1.0, h0, h1, arch="round")
    for v in (-7.5, -3.8, 0.0, 3.8):                 # west wing ground windows
        R(s, WW, (6 - v) / 16, 1.0, 1.1, 3.3, arch="round")
    for h0, h1 in ((5.05, 7.05), (8.25, 10.25)):     # west wing upper (v=0 bay = fire-escape door)
        for v in (-7.5, -3.8, 3.8):
            R(s, WW, (6 - v) / 16, 1.0, h0, h1, arch="round")
    for h in (4.35, 7.55):                           # metal fire escape, west of wing
        s.box(10.9, 12.0, -2.2, 1.4, h, h + 0.12, "roof")
        s.rail(((10.95, -2.2), (10.95, 1.4)), h + 0.12, h + 1.05, n=7)
        D(s, WW, (6 - 0.0) / 16, 0.95, h + 0.12, h + 2.5)  # access door onto platform
    for i in range(10):                              # stair, lower platform to ground (south)
        s.box(11.0, 11.9, -2.55 - i * 0.34, -2.2 - i * 0.34,
              4.35 - (i + 1) * 0.435, 4.47 - i * 0.435, "roof")
    for i in range(9):                               # stair between platforms
        s.box(11.0, 11.9, 1.05 - i * 0.38, 1.4 - i * 0.38,
              4.47 + i * 0.36, 4.59 + i * 0.36, "roof")
    s.column(8.85, 21.0, 0.35, 3.55, r=0.17)         # two free round limestone columns
    s.column(11.15, 21.0, 0.35, 3.55, r=0.17)
    for cu in (8.85, 11.15):                         # column capitals
        s.box(cu - 0.24, cu + 0.24, 20.76, 21.24, 3.42, 3.58, "trim")
    s.box(8.6, 11.4, 20.85, 21.15, 3.55, 3.8, "trim")   # porch front beam
    s.box(8.6, 8.82, 19.8, 21.1, 3.55, 3.8, "trim")     # side beams (open sides below)
    s.box(11.18, 11.4, 19.8, 21.1, 3.55, 3.8, "trim")
    s.box(8.35, 9.05, 21.02, 21.32, 3.72, 3.9, "trim")  # returned eaves
    s.box(10.95, 11.65, 21.02, 21.32, 3.72, 3.9, "trim")
    s.steps(((8.6, 21.1), (11.4, 21.1)), 0.5, w=2.2, top=0.35, n=2)
    s.chimney(12.7, -9.3, 10.4, 12.55, w=0.85)       # rear chimney, parapet break
    s.chimney(6.0, 6.7, 10.4, 12.3, w=0.8)           # second chimney, south core
    # --- materials and refinement ---
    for seg in (N, E):
        L = math.hypot(seg[1][0] - seg[0][0], seg[1][1] - seg[0][1])
        # cream glazed-brick frieze at parapet BASE, brick parapet above it
        _strips(s, seg, 0.5, L, 10.45, 11.0, "trim", 0.1, n=16)
        _strips(s, seg, 0.5, L, 0.98, 1.06, "trim", 0.1, n=16)   # belt-course cap
        nd = int(L / 0.45)
        for i in range(nd):                          # denticulated belt course at sills
            _strips(s, seg, (i + 0.5) / nd, 0.22, 0.8, 0.98, "trim", 0.1, n=1)
        _strips(s, seg, 0.5, L, 0, 0.55, "wall", 0.1, n=16)      # raised BRICK water table
        _strips(s, seg, 0.5, L, 0.55, 0.63, "wall", 0.13, n=16)  # its projecting cap course
    s.band(0, 20, 6, 19.8, 11.0, 11.55, mat="wall", off=0.06)    # brick parapet above frieze, core
    s.band(12, 20, -10, 6, 11.0, 11.55, mat="wall", off=0.06)    # brick parapet, wing
    for u in (3.2, 6.0, 8.8, 11.2, 14.0, 16.8):      # diamond (45-deg) brick inserts, north
        s.B.poly(s.T(0, 19.8), s.T(20, 19.8), u / 20, 0.52,
                 [(-0.5, 4.04), (0, 4.3), (0.5, 4.04), (0, 3.78)], "trim", 0.1)
    for v in (15.1, 12.1, 9.1):                      # diamond inserts, east front
        s.B.poly(s.T(20, -10), s.T(20, 19.8), (v + 10) / 29.8, 0.52,
                 [(-0.5, 4.04), (0, 4.3), (0.5, 4.04), (0, 3.78)], "trim", 0.1)
    _strips(s, ((8.6, 21.15), (11.4, 21.15)), 0.5, 1.7, 3.6, 3.76, "wall", 0.04, n=5)  # HOTEL sign band on porch beam
    # metal-clad additions: standing seams + openings, not flat grey boxes
    for u in [1.9 + i * 0.9 for i in range(11)]:
        _strips(s, ((1, -2), (11.6, -2)), (u - 1) / 10.6, 0.07, 0, 3.1, "roof", 0.05, n=1)
    for u in (3.4, 6.3, 9.2):
        R(s, ((1, -2), (11.6, -2)), (u - 1) / 10.6, 1.0, 1.0, 2.6)
    D(s, ((11.6, -2), (11.6, 6)), 0.35, 0.95, 0.05, 2.3)
    for u in [13.5 + i * 0.9 for i in range(7)]:
        _strips(s, ((12.6, -13), (19.4, -13)), (u - 12.6) / 6.8, 0.07, 0, 2.5, "roof", 0.05, n=1)
    D(s, ((12.6, -13), (19.4, -13)), 0.3, 0.95, 0.05, 2.2)
    R(s, ((12.6, -13), (19.4, -13)), 0.72, 0.95, 0.95, 2.15)
    s.band(0, 20, 6, 19.8, 4.28, 4.45, mat="trim", off=0.07)    # storey band
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Three-story brick hotel, L-plan core + east wing, cream parapet frieze, columned gable vestibule.")
if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5,
                      texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "held",
                              "footprintProblem": "too-big",
                              "heldReason": "HELD independent judge mean 3.0, footprint fit 2.0 too-big: modelled in east portion of merged block c1c2e5c0, coordinator merge/split required; stage-5 fixes applied, re-judge follows"}))
