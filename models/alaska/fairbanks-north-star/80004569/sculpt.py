#!/usr/bin/env python3
"""Oddfellows House, Fairbanks (80004569). Evidence: Two-story horizontal shiplap, peaked corrugated metal roof; rear drops to one story + boiler shed; entrance set back ~15ft; bathhouse receiving room/hallway to boiler shed, clinic fronting First Avenue
Match: NRHP point lat 64.8709 wrong (~3km north, no candidates); reassigned footprint at published coordinates 64.84444,-147.72750, 825 1st Ave at Cowles (Wikipedia Oddfellows Hall Fairbanks, checked 2026-12-30), 219m2/28x10.1m long bathhouse plan fits. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "80004569"; NAME = 'Oddfellows House'
GERS = "968b912c-f067-4fed-be97-3e865d0308b0"
ANG = 61.7; EAVE = 6.2; TOTAL = 8.8
WALL = [0.76, 0.7, 0.6, 1]; ROOF = [0.52, 0.53, 0.52, 1]; ACCENT = [0.28, 0.26, 0.24, 1]; TEXTURE = "clapboard"
ANCHOR = (-147.72743628571428, 64.84442844285715)
WKB = "0103000000010000000800000061c1fd80477762c0e911fea0093650405fb939f0457762c07d83e5be0b3650409d3b0b8c467762c01ed7d0170c36504068fa360e467762c04d2abfb10c365040f17e81c5467762c0885979130d365040e690d442497762c01391aba2093650404c2e6b07487762c072ca92ef0836504061c1fd80477762c0e911fea009365040"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '968b912c-f067-4fed-be97-3e865d0308b0', 'version': 1, 'outline': [[-147.7274785, 64.8443377], [-147.7272874, 64.8444669], [-147.7273617, 64.8444881], [-147.7273017, 64.8445248], [-147.7273891, 64.8445481], [-147.727693, 64.8443381], [-147.7275426, 64.8442954], [-147.7274785, 64.8443377]]},
]
U0, U1, V0, V1 = -11, 6, -4.6, 4.6  # main block, footprint UV metres
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import (UVSculptor, Builder, install_panelization,
    footprint_from_wkb, uv_transform, ModelSpec, write_model, P)

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def seg_walls(s, u0, u1, v0, v1, h0, h1, sides="NESW", mat="wall"):
    """Walls in ~4m panels so renderers sort openings correctly."""
    if (u1 - u0) >= (v1 - v0):
        n = max(1, int((u1 - u0) / 4) + 1)
        for i in range(n):
            a, b = u0 + (u1 - u0) * i / n, u0 + (u1 - u0) * (i + 1) / n
            sd = "".join(c for c in sides if c in "NS" or (c == "W" and i == 0) or (c == "E" and i == n - 1))
            s.walls(a, b, v0, v1, h0, h1, mat=mat, sides=sd)
    else:
        n = max(1, int((v1 - v0) / 4) + 1)
        for i in range(n):
            a, b = v0 + (v1 - v0) * i / n, v0 + (v1 - v0) * (i + 1) / n
            sd = "".join(c for c in sides if c in "EW" or (c == "S" and i == 0) or (c == "N" and i == n - 1))
            s.walls(u0, u1, a, b, h0, h1, mat=mat, sides=sd)

def proud_windows(s, centre=(0, 0)):
    """Stage-5 lesson: openings as shallow proud boxes offset outward;
    flat polys were diagonal-clipped by centroid-sorted renderers."""
    orig = s.win
    def win(seg, t, w, h0, h1, kind="rect", mat="accent"):
        if kind not in ("rect", "door", "gothic"):
            return orig(seg, t, w, h0, h1, kind, mat)
        cu = seg[0][0] + (seg[1][0] - seg[0][0]) * t
        cv = seg[0][1] + (seg[1][1] - seg[0][1]) * t
        du, dv = seg[1][0] - seg[0][0], seg[1][1] - seg[0][1]
        L = math.hypot(du, dv) or 1; tu, tv = du / L, dv / L
        nu, nv = tv, -tu
        if (cu - centre[0]) * nu + (cv - centre[1]) * nv < 0: nu, nv = -nu, -nv
        def bx(half_w, off, half_d, a, b, m):
            pts = [(cu + nu * (off + sn * half_d) + tu * st * half_w,
                    cv + nv * (off + sn * half_d) + tv * st * half_w)
                   for sn in (-1, 1) for st in (-1, 1)]
            c = [(pts[0], a), (pts[1], a), (pts[3], a), (pts[2], a),
                 (pts[0], b), (pts[1], b), (pts[3], b), (pts[2], b)]
            for f in ((3, 2, 6, 7), (1, 0, 4, 5), (2, 0, 4, 6), (1, 3, 7, 5), (7, 6, 5, 4)):
                s.B.g.quad(m, *[P(s.T(*c[i][0]), c[i][1]) for i in f])
        bx(w / 2 + 0.09, 0.03, 0.09, h0 - 0.07, h1 + 0.07, "trim")
        bx(w / 2, 0.09, 0.09, h0, h1, mat)
        bx(0.035, 0.17, 0.03, h0, h1, "trim")
        if kind == "rect":
            bx(w / 2, 0.17, 0.03, (h0 + h1) / 2 - 0.035, (h0 + h1) / 2 + 0.035, "trim")
    s.win = win


install_panelization(Builder, [True, 1.7])  # panelized walls (painter-sort)


def build():
    s = UVSculptor(PTS, T, _th); proud_windows(s)
    # === stage 1: footprint lock + massing ===
    seg_walls(s, -11, 6, -4.6, 4.6, 0, 6.2)
    s.roof_gable(-11,6,-4.6,4.6,6.2,8.8,axis='u',over=0.35)
    seg_walls(s, 6, 13.5, -3.8, 3.8, 0, 3.2)
    s.roof_shed_u(6,13.5,-3.8,3.8,4.4,3.2,over=0.25)
    # === stage 2: openings/features ===
    for t in [0.083, 0.25, 0.417, 0.583, 0.75, 0.917]: s.win(((U0,V1),(U1,V1)),t,1.0,1.4,3.0999999999999996,'rect')
    for t in [0.083, 0.25, 0.417, 0.583, 0.75, 0.917]: s.win(((U1,V0),(U0,V0)),t,1.0,1.4,3.0999999999999996,'rect')
    for t in [0.25, 0.75]: s.win(((U1,V0),(U1,V1)),t,1.0,1.4,3.0999999999999996,'rect')
    for t in [0.25, 0.75]: s.win(((U0,V1),(U0,V0)),t,1.0,1.4,3.0999999999999996,'rect')
    for t in [0.083, 0.25, 0.417, 0.583, 0.75, 0.917]: s.win(((U0,V1),(U1,V1)),t,1.0,4.6,6.3,'rect')
    for t in [0.083, 0.25, 0.417, 0.583, 0.75, 0.917]: s.win(((U1,V0),(U0,V0)),t,1.0,4.6,6.3,'rect')
    for t in [0.25, 0.75]: s.win(((U1,V0),(U1,V1)),t,1.0,4.6,6.3,'rect')
    for t in [0.25, 0.75]: s.win(((U0,V1),(U0,V0)),t,1.0,4.6,6.3,'rect')
    # === stage 3: materials/refinement ===
    s.box(-13.5,-11,-3.4,3.4,0,3.0,'wall'); s.box(-13.7,-10.8,-3.6,3.6,3.0,3.3,'roof'); s.win(((-13.5,-3.4),(-13.5,3.4)),0.5,1.2,0.1,2.5,'door'); s.chimney(11,0,4.0,6.0,w=0.55,mat='accent')
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
