#!/usr/bin/env python3
"""Entrance Station, Devils Tower National Monument (00000853).
Evidence: nomination Section 7 + Photos 1,3 viewed. Small rectangular
one-story log building (NPS Rustic, 1941) on sandstone foundation,
reverse saddle-notched logs painted brown, wood-shingle gable roof with
overhanging eaves/exposed purlins+rafters, central stone chimney, louvered
vent under each gable end, 8x14 ft entrance porch on SE corner over
flagstone entry. Doors: Z-braced front (2-light), boarded front (6-light),
Z-braced rear (4-light). Windows: 8-light triple on east+south, double
8-light west, 4-light casements north. Match: top candidate a9c63ecd
named 'Entrance Station', 92.9 m2, 11.2x8.25 m rectangle - size/name/place
converge. u ESE along long axis, south facade v=-4.12, east gable u=+5.6.
Sculpt origin = footprint ring vertex-mean anchor.
No arguments; writes candidate.gltf beside itself. No generator, no photo textures."""
FOOTPRINTS=[
 {'gersId': 'a9c63ecd-0892-46f4-8f45-617a169a3b15', 'version': 2, 'outline': [[-104.7003946, 44.5893898], [-104.7005218, 44.5894338], [-104.7005674, 44.5893667], [-104.7004402, 44.5893228], [-104.7003946, 44.5893898]]},
]
import math, sys
from pathlib import Path

REF = "00000853"; NAME = "Entrance Station--Devils Tower National Monument"
GERS = "a9c63ecd-0892-46f4-8f45-617a169a3b15"
ANG = -25.7; EAVE = 2.75; TOTAL = 5.35
WALL = [0.4, 0.28, 0.18, 1]; ROOF = [0.23, 0.19, 0.16, 1]  # brown logs / wood shingle
ACCENT = [0.16, 0.18, 0.19, 1]; TEXTURE = "clapboard"
ANCHOR = (-104.70046372, 44.58938058)
WKB = "01030000000100000005000000e152df43d32c5ac049ccfd1f714b4640a5486359d52c5ac019141791724b464033e9a518d62c5ac0fcec365e704b464070f32103d42c5ac0c164f4ed6e4b4640e152df43d32c5ac049ccfd1f714b4640"
CU, CV = -1.12, -0.83  # footprint centre offset in uv from vertex-mean anchor
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, install_panelization, P
from manual_lib import Builder
PANEL=[True,2.4]
install_panelization(Builder,PANEL)

PTS = footprint_from_wkb(WKB, *ANCHOR)
_T0, _th = uv_transform(ANG)
def T(u, v): return _T0(u + CU, v + CV)


def build():
    s = UVSculptor(PTS, T, _th, gable_panel_step=2.4)
    s.B.c = s.T(0, 0)
    def strip(seg, t, w, h0, h1, mat="trim", off=0.16):
        s.B.poly(s.T(*seg[0]), s.T(*seg[1]), t, w, [(-.5, h0), (.5, h0), (.5, h1), (-.5, h1)], mat, off)
    def diag(seg, t, w, h0, h1, mat="roof"):
        # diagonal Z-brace on a door face
        s.B.poly(s.T(*seg[0]), s.T(*seg[1]), t, w,
                 [(-.42, h0), (.42, h1 - 0.18), (.42, h1), (-.42, h0 + 0.18)], mat, 0.2)
    # 11.2 x 8.25 m log rectangle rooted in the footprint (CU/CV offset)
    s.walls(-5.6, 5.6, -4.12, 4.12, 0, EAVE)
    # reverse saddle-notched log courses: light sapling-pole chinking lines
    # between brown log courses, proud alternating corner crowns
    for i in range(7):
        h = 0.45 + i * 0.36
        s.seg((-5.6, -4.12), (2.0, -4.12), h + 0.28, h + 0.345, "trim", 0.04)  # chink, stops at porch recess
        s.seg((5.6, 4.12), (-5.6, 4.12), h + 0.28, h + 0.345, "trim", 0.04)
        s.seg((5.6, -4.12), (5.6, 4.12), h + 0.28, h + 0.345, "trim", 0.04)
        s.seg((-5.6, 4.12), (-5.6, -4.12), h + 0.28, h + 0.345, "trim", 0.04)
        for (cu_, cv_) in ((-5.6, -4.12), (5.6, -4.12), (5.6, 4.12), (-5.6, 4.12)):
            du, dv = (0.62, 0.34) if i % 2 else (0.34, 0.62)
            s.box(cu_ - du / 2, cu_ + du / 2, cv_ - dv / 2, cv_ + dv / 2, h, h + 0.27, "wall")
    s.roof_gable(-5.6, 5.6, -4.12, 4.12, EAVE, 4.7, axis="u", over=0.55)
    # exposed rafter tails: small, dark, in the eave shadow (not pale brackets)
    for v in (-4.58, 4.58):
        for i in range(11):
            u = -5.0 + i * 1.0
            s.box(u - 0.07, u + 0.07, v - 0.22, v + 0.22, 2.52, 2.72, "roof")
    # central stone chimney (grey stone, coursed) + metal vent pipe
    s.box(-0.95, 0.15, -0.55, 0.55, 3.4, 5.12, "roof")
    for h in (4.0, 4.45, 4.9):
        s.box(-1.0, 0.2, -0.6, 0.6, h, h + 0.07, "accent")
    s.box(-1.05, 0.25, -0.65, 0.65, 5.12, TOTAL, "roof")       # chimney cap
    s.cyl(0.85, 0.45, 0.09, 4.1, 5.3, "accent", seg=8)        # metal vent pipe
    south = ((-5.6, -4.12), (5.6, -4.12)); north = ((5.6, 4.12), (-5.6, 4.12))
    east = ((5.6, -4.12), (5.6, 4.12)); west = ((-5.6, 4.12), (-5.6, -4.12))
    def multi(seg, t, n, w=0.68, h0=1.0, h1=2.3):
        # divided 8-light sashes with wood frames, not one black slab
        L = math.hypot(seg[1][0] - seg[0][0], seg[1][1] - seg[0][1])
        for k in range(n):
            tt = t + (k - (n - 1) / 2) * (w + 0.14) / L
            s.win(seg, tt, w, h0, h1)
            strip(seg, tt, w, h0 + 0.42, h0 + 0.5, off=0.2)    # sash rail (8-light division)
            strip(seg, tt, w, h0 + 0.85, h0 + 0.93, off=0.2)
    multi(south, 0.232, 3)                                     # 8-light triple, south
    multi(east, 0.5, 3)                                        # 8-light triple, east gable
    multi(west, 0.5, 2)                                        # double 8-light, west
    multi(north, 0.679, 1, w=0.8, h0=1.1, h1=2.2)              # north casements
    multi(north, 0.366, 2, w=0.62, h0=1.1, h1=2.2)
    for seg in (east, west):                                   # louvered gable vents
        strip(seg, 0.5, 0.72, 3.3, 4.0, mat="accent")
        for h in (3.42, 3.6, 3.78):
            strip(seg, 0.5, 0.72, h, h + 0.07, mat="wall", off=0.2)
    # SE entrance porch: recessed bay under the south eave over a flagstone
    # entry -- shadowed recess panel, corner posts, door visible inside
    strip(south, 0.83, 3.9, 0.05, 2.58, mat="accent", off=0.02)
    for u in (2.35, 5.42):
        s.column(u, -4.62, 0, 2.68, r=0.12, mat="wall")        # porch posts at eave line
    s.box(1.95, 5.75, -5.25, -4.0, 0, 0.16, "trim")            # flagstone entry slab
    s.box(3.1, 5.1, -7.6, -5.25, 0, 0.1, "trim")               # flagstone walk
    s.win(south, 0.875, 1.0, 0, 2.2, "door")                   # Z-braced front door in porch
    diag(south, 0.875, 1.0, 0.25, 1.95)
    strip(south, 0.875, 1.0, 0.22, 0.36, mat="roof", off=0.2)
    strip(south, 0.875, 1.0, 1.92, 2.06, mat="roof", off=0.2)
    s.win(south, 0.607, 1.0, 0, 2.2, "door")                   # boarded front door, 6-light
    strip(south, 0.607, 0.94, 0.08, 2.12, mat="trim", off=0.14)  # boarding boards
    for h in (0.55, 1.05, 1.55):
        strip(south, 0.607, 0.94, h, h + 0.06, mat="roof", off=0.2)
    s.win(north, 0.857, 1.0, 0, 2.2, "door")                   # Z-braced rear door, 4-light
    diag(north, 0.857, 1.0, 0.25, 1.45)
    for d in (-0.24, 0.24):
        strip(north, 0.857 + d / 11.2, 0.36, 1.55, 2.05, mat="trim", off=0.2)
    # sandstone foundation with stone joints
    s.band(-5.6, 5.6, -4.12, 4.12, 0, 0.45, mat="trim", off=0.07)
    for i in range(9):
        u = -4.9 + i * 1.22
        for v in (-4.12, 4.12):
            s.box(u - 0.04, u + 0.04, v - 0.1, v + 0.1, 0.02, 0.43, "roof")
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "One-story log walls eave 2.75 m, wood-shingle ridge 4.7 m, stone chimney 5.35 m (photo proportion; Overture height 3.28 m).")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, texture_from_stage=3, wall_color_from_stage=3,
                      extras={"held": True, "stage": 5, "status": "pending-rejudge",
                              "heldReason": "pending-rejudge after stage-5 fix; name+size match a9c63ecd 'Entrance Station' 11.2x8.25m; anchor unverified"}))
