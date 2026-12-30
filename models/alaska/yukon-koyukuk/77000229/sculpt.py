#!/usr/bin/env python3
"""Nenana Depot, Nenana (77000229). Evidence: 'The total building is 98 feet in length and 24 feet in width'; centre section '30\'6" in width', 3ft wider north, 3\'6" south 'medium (30 degree) hip roof is shingled and has a wide overhand all around, with a 12 foot porch-like extension at the east end'; shiplap siding 'painted a light tan, the roof and trim are painted green' Photo: long low depot, wide hip roof on knee braces, bay window at centre, doors/windows along track side
Match: NRHP point candidates rejected (nearest 189m, no identity); reassigned footprint at published depot coordinates 64.56437,-149.09589 / 900 A Street (Wikipedia Nenana Depot, checked 2026-12-30), 438m2/37.4x12.8m vs documented 98x24ft (29.9x7.3m) + wider centre section: footprint too-big (platform/porch traced), documented depot modeled inside. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "77000229"; NAME = 'Nenana Depot'
GERS = "aa20041e-5bea-480c-8197-419abcbeb617"
ANG = 0.3; EAVE = 3.4; TOTAL = 5.9
WALL = [0.78, 0.7, 0.55, 1]; ROOF = [0.25, 0.38, 0.3, 1]; ACCENT = [0.18, 0.3, 0.24, 1]; TEXTURE = "clapboard"
ANCHOR = (-149.09585686666665, 64.56440486666666)
WKB = "010300000001000000070000008d3743bb14a362c007f5e3e51f245040fe9364c214a362c0d91a5b191e2450405b817c640ea362c044447b061e245040b484c65d0ea362c014d1afad1f245040699082a710a362c0bacd65b41f2450409e3017a710a362c0191bbad91f2450408d3743bb14a362c007f5e3e51f245040"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'aa20041e-5bea-480c-8197-419abcbeb617', 'version': 1, 'outline': [[-149.0962807, 64.5644469], [-149.0962841, 64.5643371], [-149.0955069, 64.5643326], [-149.0955037, 64.5644335], [-149.095783, 64.5644351], [-149.0957828, 64.564444], [-149.0962807, 64.5644469]]},
]
U0, U1, V0, V1 = -14.9, 14.9, -3.65, 3.65  # main block, footprint UV metres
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
    seg_walls(s, -14.9, 14.9, -3.65, 3.65, 0, 3.4)
    s.roof_hip(-14.9,14.9,-3.65,3.65,3.4,5.9,2.43,over=0.35)
    seg_walls(s, -4.6, 4.6, -4.65, 4.65, 0, 3.4)
    s.roof_hip(-4.6,4.6,-4.65,4.65,3.4,5.9,3.07,over=0.35)
    # === stage 2: openings/features ===
    for t in [0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944]: s.win(((U0,V1),(U1,V1)),t,1.0,1.2,2.9,'rect')
    for t in [0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929]: s.win(((U1,V0),(U0,V0)),t,1.0,1.2,2.9,'rect')
    for t in [0.25, 0.75]: s.win(((U1,V0),(U1,V1)),t,1.0,1.2,2.9,'rect')
    for t in [0.25, 0.75]: s.win(((U0,V1),(U0,V0)),t,1.0,1.2,2.9,'rect')
    # === stage 3: materials/refinement ===
    s.box(14.9,18.3,-3.4,3.4,0,0.2,'trim'); [s.column(18.1,v,0,3.0,r=0.11) for v in (-3.2,0,3.2)]; s.box(14.7,18.5,-3.7,3.7,3.0,3.2,'roof'); s.brackets(((-14.9,3.65),(14.9,3.65)),3.35,n=12); s.win(((-4.6,4.65),(4.6,4.65)),0.5,2.6,1.0,2.9,'rect'); s.win(((-14.9,3.65),(14.9,3.65)),0.62,1.2,0.1,2.6,'door'); s.chimney(-9,0,5.2,6.6,w=0.6,mat='accent')
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
