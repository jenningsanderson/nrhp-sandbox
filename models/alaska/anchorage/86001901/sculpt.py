#!/usr/bin/env python3
"""Kimball's Store, Anchorage (86001901). Evidence: 60x40ft wood-frame store, false front to north, six bays/two storefronts, display windows with transoms, skirt roof, plain false front with horizontal siding, frieze and boxed soffit Roof slants from 2-story east to 1-story west, east seventh bay, arctic entry west Photos: white false-front store, KIMBALL'S/Gold Pan signs, storefront awnings, corner entry
Match: exact-name Kimball Building pool footprint 275m2/23.1x14.5m, h4.56, 368m from NRHP point; documented 60x40ft store smaller, footprint too-big, documented store modeled inside. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "86001901"; NAME = "Kimball's Store"
GERS = "f39f3285-53a3-4a5d-b388-842095d29a27"
ANG = 93.8; EAVE = 6.9; TOTAL = 8.8
WALL = [0.88, 0.86, 0.81, 1]; ROOF = [0.44, 0.42, 0.4, 1]; ACCENT = [0.16, 0.18, 0.2, 1]; TEXTURE = "clapboard"
ANCHOR = (-149.89171556000002, 61.21732591)
WKB = "0103000000010000000b000000d1e638b789bc62c0bd2e0d0dd59b4e408d73e5fd89bc62c0e6adba0ed59b4e408460fa038abc62c0e4086355ce9b4e40db2ad20e89bc62c0900a0852ce9b4e402b1b310e89bc62c0c679eef3ce9b4e40885d256988bc62c0073b6af1ce9b4e40bdfdb96888bc62c0780ab952cf9b4e40ff4b080c88bc62c04e8b0b51cf9b4e40ed0e290688bc62c016325706d59b4e40e4b3869c88bc62c040b10408d59b4e40d1e638b789bc62c0bd2e0d0dd59b4e40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[{'gersId': 'f39f3285-53a3-4a5d-b388-842095d29a27', 'version': 3, 'outline': [[-149.891811, 61.2174393], [-149.8918447, 61.2174395], [-149.8918476, 61.2172343], [-149.8917307, 61.2172339], [-149.8917304, 61.2172532], [-149.8916517, 61.2172529], [-149.8916515, 61.2172645], [-149.8916073, 61.2172643], [-149.8916045, 61.2174385], [-149.8916762, 61.2174387], [-149.891811, 61.2174393]]}]
U0, U1, V0, V1 = -9.1, 9.1, -6.1, 6.1  # main block, footprint UV metres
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
    seg_walls(s, -9.1, 9.1, -6.1, 6.1, 0, 6.9)
    s.roof_shed_u(-9.1,9.1,-6.1,6.1,6.15,7.85,over=0.3)  # roof slants two-storey east to one-storey west
    # === stage 2: openings/features ===
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((U0,V1),(U1,V1)),t,1.0,4.4,6.1000000000000005,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U0,V0)),t,1.0,4.4,6.1000000000000005,'rect')
    for t in [0.25, 0.75]: s.win(((U1,V0),(U1,V1)),t,1.0,4.4,6.1000000000000005,'rect')
    for t in [0.25, 0.75]: s.win(((U0,V1),(U0,V0)),t,1.0,4.4,6.1000000000000005,'rect')
    # === stage 3: materials/refinement ===
    s.box(U0,U1,V1,V1+0.45,0,8.8,'wall'); s.box(U0+0.5,U1-0.5,V1+0.45,V1+0.62,7.3,8.4,'trim'); [s.win(((U0,V1+0.45),(U1,V1+0.45)),t,2.0,0.8,3.2) for t in (0.16,0.38,0.62,0.84)]; s.win(((U0,V1+0.45),(U1,V1+0.45)),0.5,1.4,0.1,3.2,'door'); s.box(U0,U1,V1+0.45,V1+1.7,3.55,3.8,'roof'); [s.column(u,V1+1.55,0,3.55,r=0.09) for u in (-8.5,-4.3,0,4.3,8.5)]; s.box(U0-1.6,U0,V1-2.2,V1+0.4,0,3.1,'wall')
    # === stage 5: judge fix (97ac642f) ===
    # transom band over the storefront, divided per bay
    s.box(U0,U1,V1+0.45,V1+0.6,3.28,3.58,'accent')
    for i in range(9):
        u=U0+0.6+i*2.15; s.box(u,u+0.14,V1+0.6,V1+0.7,3.28,3.58,'trim')
    # east seventh bay: projecting display bay at the east end of the front
    seg_walls(s,7.6,9.6,V1+0.45,V1+1.35,0,3.55)
    s.win(((7.6,V1+1.35),(9.6,V1+1.35)),0.5,1.5,0.8,3.2)
    s.box(7.45,9.75,V1+0.35,V1+1.5,3.55,3.8,'roof')
    # regular side windows, both elevations, both floors
    for (h0,h1) in ((1.1,2.9),(4.4,6.1)):
        for t in (0.22,0.5,0.78):
            s.win(((U1,V0),(U1,V1)),t,0.95,h0,h1); s.win(((U0,V1),(U0,V0)),t,0.95,h0,h1)
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height 4.558335304260254.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
