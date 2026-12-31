#!/usr/bin/env python3
"""David, Leopold, House, Anchorage (86001900). Evidence: 25x40ft 1.5-story bungalow, offset front gables for porch and main roof, broad gentle roof with deep bracket eaves, bay window, side porch and dormer to F St, flared base, clapboard, tri-color scheme (grey shades, white trim) Photos: grey clapboard bungalow, front gable porch on columns, bay window, dormer, bracketed eaves
Match: nearest candidate 149m2/16.6x11.0m at 11.7m, h6.82, assumptive; documented 25x40ft house smaller, footprint too-big, documented house modeled inside. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "86001900"; NAME = 'David, Leopold, House'
GERS = "b5fd9d09-0ae3-4fec-a88d-a35d76de6a38"
ANG = 82.9; EAVE = 4.7; TOTAL = 7.3
WALL = [0.58, 0.6, 0.62, 1]; ROOF = [0.34, 0.33, 0.32, 1]; ACCENT = [0.9, 0.89, 0.85, 1]; TEXTURE = "clapboard"
ANCHOR = (-149.89383987000002, 61.22073656)
WKB = "0103000000010000000b0000004c2a64f899bc62c0a2b19bbe439c4e40da82ef479bbc62c007edd5c7439c4e40e09ee74f9bbc62c0c26625523f9c4e40a82105aa9abc62c0daa8f34d3f9c4e405831a6aa9abc62c0a49531f43e9c4e40990cc7f399bc62c0271829ef3e9c4e40dbcd42f199bc62c068a55a55409c4e40eace13cf99bc62c0d3e58354409c4e406d510bca99bc62c0c0401020439c4e40ab49a6f999bc62c05500e720439c4e404c2a64f899bc62c0a2b19bbe439c4e40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[{'gersId': 'b5fd9d09-0ae3-4fec-a88d-a35d76de6a38', 'version': 3, 'outline': [[-149.8937952, 61.2208174], [-149.8939552, 61.2208185], [-149.893959, 61.2206824], [-149.8938799, 61.2206819], [-149.8938802, 61.2206712], [-149.893793, 61.2206706], [-149.8937918, 61.2207133], [-149.8937755, 61.2207132], [-149.8937731, 61.2207985], [-149.8937958, 61.2207986], [-149.8937952, 61.2208174]]}]
U0, U1, V0, V1 = -6.1, 6.1, -3.8, 3.8  # main block, footprint UV metres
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
    seg_walls(s, -6.1, 6.1, -3.8, 3.8, 0, 4.7)
    s.roof_gable(-6.1,6.1,-3.8,3.8,4.7,7.3,axis='u',over=0.35)
    # === stage 2: openings/features ===
    for t in [0.167, 0.5, 0.833]: s.win(((U0,V1),(U1,V1)),t,1.0,1.2,2.9,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U0,V0)),t,1.0,1.2,2.9,'rect')
    for t in [0.25, 0.75]: s.win(((U1,V0),(U1,V1)),t,1.0,1.2,2.9,'rect',mat='roof')
    for t in [0.25, 0.75]: s.win(((U0,V1),(U0,V0)),t,1.0,1.2,2.9,'rect',mat='roof')
    # === stage 3: materials/refinement ===
    s.box(-1.0,4.8,V1,V1+1.7,0,3.2,'wall'); s.roof_gable(-1.2,5.0,V1-0.1,V1+1.9,3.2,4.6,axis='u',over=0.25); [s.column(u,V1+1.55,0,3.2) for u in (-0.6,1.8,4.4)]; s.win(((-1.0,V1+1.7),(4.8,V1+1.7)),0.35,1.1,0.15,2.6,'door'); s.box(-5.6,-3.4,V1,V1+0.8,0.7,3.4,'wall'); s.win(((-5.6,V1+0.8),(-3.4,V1+0.8)),0.5,1.4,1.1,3.0); s.dormer(0,V0,'S',4.1,w=1.6,h=1.5); s.brackets(((U0,V1+0.35),(U1,V1+0.35)),4.6,n=8); s.band(U0,U1,V0,V1,0,0.85,mat='accent',off=0.14)
    # === stage 5: judge fix (97ac642f) ===
    # flared base skirt: three stepped layers widening toward the ground
    for (off,h0,h1) in ((0.3,0.0,0.3),(0.2,0.3,0.58),(0.11,0.58,0.85)):
        s.band(U0,U1,V0,V1,h0,h1,mat='wall',off=off)
    # deeper bracketed eaves on rear and both ends (front already bracketed)
    s.brackets(((U1,V0-0.35),(U0,V0-0.35)),4.6,n=8)
    s.brackets(((U1+0.35,V0),(U1+0.35,V1)),4.6,n=5)
    s.brackets(((U0-0.35,V1),(U0-0.35,V0)),4.6,n=5)
    # tri-colour scheme: pale trim band at the eave over grey clapboard
    s.band(U0,U1,V0,V1,4.32,4.62,mat='accent',off=0.09)
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height 6.820154190063477.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
