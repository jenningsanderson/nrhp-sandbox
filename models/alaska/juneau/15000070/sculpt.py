#!/usr/bin/env python3
"""Rudy-Kodzoff House, Juneau (15000070). Evidence: Section 7 read in
full; nomination Photos PDF is a not-digitized placeholder (text-only).
1.5-story Craftsman bungalow, 28x32 ft, concrete/stucco walls, steeply pitched
front-gabled roof with triangular knee braces and exposed rafters, shed-roofed
dormer on south elevation, concrete covered porch on piers with Doric columns
wrapping front and south side, cement block chimney. Origin = anchor.Stage 5 fix: house+porch inside footprint ring; documented opening counts + geometric upper sash; true shed dormer with shingle body; knee braces/rafter tails; proud openings, wall baseColorFactor. PENDING RE-JUDGE.
"""
import math, sys
from pathlib import Path

REF = "15000070"; NAME = 'Rudy-Kodzoff House'
GERS = "07a316e4-f771-4c71-9b15-ed735011e539"
ANG = 176; EAVE = 3.7; TOTAL = 7.3
WALL = [0.85, 0.8, 0.7, 1]; ROOF = [0.36, 0.34, 0.33, 1]; ACCENT = [0.3, 0.24, 0.18, 1]; TEXTURE = "stucco"
ANCHOR = (-134.5817776375, 58.3748039)
WKB = "0103000000010000000900000086a9d2bb9dd260c080f10c1afa2f4d409dff0d909ed260c0a9e04b3cfb2f4d407f2b7ef89ed260c01b88c0ecf92f4d4082250d249ed260c05dd9aac9f82f4d4062fe65529ed260c0e0a35934f82f4d40151f9f909dd260c02828452bf72f4d404ea2b9a99cd260c01bb6d210fa2f4d4065e1eb6b9dd260c068f1bd1afb2f4d4086a9d2bb9dd260c080f10c1afa2f4d40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '07a316e4-f771-4c71-9b15-ed735011e539', 'version': 2, 'outline': [[-134.5817546, 58.37482], [-134.5818558, 58.3748546], [-134.5819056, 58.3748146], [-134.5818043, 58.3747799], [-134.5818264, 58.3747621], [-134.581734, 58.3747305], [-134.5816239, 58.3748189], [-134.5817165, 58.3748506], [-134.5817546, 58.37482]]},
]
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


install_panelization(Builder, [True, 1.7])  # stage 5: panelized walls (painter-sort)

def proud_windows(s, centre=(0, 0)):
    """Stage 5: openings as shallow proud boxes offset outward; flat polys
    were diagonal-clipped by centroid-sorted (painter) renderers."""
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
        if kind == "gothic":
            bx(w / 2 + 0.14, 0.03, 0.09, h0 - 0.07, h1 + 0.07, "trim")
            bx(w / 2, 0.09, 0.09, h0, h1 - w * 0.5, mat)
            bx(0.035, 0.17, 0.03, h0, h1 - w * 0.35, "trim")
            bx(w / 2, 0.17, 0.03, (h0 + h1) / 2 - 0.035, (h0 + h1) / 2 + 0.035, "trim")
            for half, off, hh, m in ((w/2+0.14, 0.12, h1+0.07, "trim"), (w/2, 0.18, h1, mat)):
                a = (cu - tu*half + nu*off, cv - tv*half + nv*off)
                b = (cu + tu*half + nu*off, cv + tv*half + nv*off)
                cc = (cu + nu*off, cv + nv*off)
                s.B.g.triangle(m, P(s.T(*a), h1 - w*0.5), P(s.T(*b), h1 - w*0.5), P(s.T(*cc), hh))
            return
        bx(w / 2 + 0.09, 0.03, 0.09, h0 - 0.07, h1 + 0.07, "trim")  # surround
        bx(w / 2, 0.09, 0.09, h0, h1, mat)                          # sash/leaf
        bx(0.035, 0.17, 0.03, h0, h1, "trim")                       # mullion/stile
        if kind == "rect":
            bx(w / 2, 0.17, 0.03, (h0 + h1) / 2 - 0.035, (h0 + h1) / 2 + 0.035, "trim")
    s.win = win


def build():
    s = UVSculptor(PTS, T, _th); proud_windows(s, centre=(-1, 2.3))
    # Stage 5: documented 28x32 ft house (8.5x9.8 m) + wrap porch fitted
    # INSIDE footprint u[-8.8,7.5] v[-5.4,7.9] (porch previously spilled
    # south of the ring). House u[-5.2,3.3] v[-2.6,7.2]; porch east+south.
    seg_walls(s, -5.2, 3.3, -2.6, 7.2, 0.7, EAVE)                 # raised basement + main floor
    s.roof_gable(-5.2, 3.3, -2.6, 7.2, EAVE, TOTAL, axis="u", over=0.65)
    s.box(3.3, 6.0, -2.6, 7.2, 0.7, 1.05, "trim")                 # front porch deck
    s.box(-1.0, 6.0, -5.3, -2.6, 0.7, 1.05, "trim")               # south porch deck
    s.roof_shed_u(3.3, 6.2, -2.8, 7.4, 3.8, 3.35, over=0.25)      # porch roof, front (lighter)
    s.roof_shed_v(-1.0, 6.2, -5.5, -2.4, 3.3, 3.75, over=0.25)    # porch roof, south
    # Openings: documented counts (text-only evidence). All 30x64 in
    # windows identical, geometric-pattern upper sash (diamond lite added).
    wins = []
    def W(seg, tt, w=0.78, h0=1.5, h1=3.15):
        s.win(seg, tt, w, h0, h1); wins.append((seg, tt, w, h0, h1))
    front = ((3.3, 7.2), (3.3, -2.6))                             # east front under gable
    s.win(front, 0.58, 1.1, 1.15, 3.3, "door")                    # entry offset south
    W(front, 0.78)                                                # single south of entry
    W(front, 0.30); W(front, 0.40)                                # pair north of entry
    W(front, 0.455, h0=4.6, h1=6.1); W(front, 0.545, h0=4.6, h1=6.1)  # gable pair
    south = ((-5.2, -2.6), (3.3, -2.6))
    s.win(south, 0.88, 1.0, 1.15, 3.25, "door")                   # kitchen door
    for tt in (0.18, 0.42, 0.66): W(south, tt)                    # three evenly spaced
    north = ((3.3, 7.2), (-5.2, 7.2))
    for tt in (0.18, 0.42, 0.66, 0.90): W(north, tt)              # four north windows
    back = ((-5.2, 7.2), (-5.2, -2.6))
    W(back, 0.24); W(back, 0.34)                                  # rear bedroom pair
    W(back, 0.58, w=0.65)                                         # bathroom single
    W(back, 0.455, h0=4.6, h1=6.1); W(back, 0.545, h0=4.6, h1=6.1)  # rear gable pair
    s.box(-5.9, -5.2, 0.2, 1.4, 0, 0.9, "trim")                   # basement scuttle, rear
    s.roof_shed_u(-6.0, -5.1, 0.1, 1.5, 0.85, 1.25, over=0.1)
    for seg, tt, w, h0, h1 in wins:                               # geometric upper sash
        a, b = s.T(*seg[0]), s.T(*seg[1])
        s.B.poly(a, b, tt, w * 0.72,
                 [(0, h1 - 0.18), (0.5, h1 - 0.52), (0, h1 - 0.86), (-0.5, h1 - 0.52)],
                 "trim", 0.24)
    # Shed-roofed dormer, south slope: shingle cheeks, pair of windows.
    s.box(-2.3, 0.3, -2.45, -1.2, 4.05, 5.5, "accent")            # wood-shingle dormer body
    s.roof_shed_v(-2.45, 0.45, -2.7, 0.2, 5.55, 6.05, over=0.15)   # shed roof (single slope)
    W(((-2.3, -2.45), (0.3, -2.45)), 0.32, h0=4.3, h1=5.35)
    W(((-2.3, -2.45), (0.3, -2.45)), 0.68, h0=4.3, h1=5.35)
    # === stage 3: materials/refinement ===
    for v in (-2.3, 0.9, 4.1, 6.9):                               # Doric porch columns on piers
        s.box(5.65, 6.05, v - 0.2, v + 0.2, 0, 1.05, "accent")
        s.column(5.85, v, 1.05, 3.35, r=0.16)
    for u in (0.2, 3.0):
        s.box(u - 0.2, u + 0.2, -5.25, -4.85, 0, 1.05, "accent")
        s.column(u, -5.05, 1.05, 3.3, r=0.16)
    s.rail(((6.0, -2.6), (6.0, 7.2)), 1.05, 1.95, n=12)
    s.rail(((-1.0, -5.3), (6.0, -5.3)), 1.05, 1.95, n=10)
    s.steps(((3.3, 7.2), (3.3, -2.6)), 0.58, w=1.8, top=1.05, n=4)
    # Triangular knee braces under front-gable eaves (both corners) +
    # exposed rafter tails along the eaves.
    for v in (-2.6, 7.2):
        for dv in (-0.09, 0.09):
            tri = [(3.3, 2.75), (3.3, 3.72), (4.35, 3.72)]
            s.B.g.triangle("accent", *[P(s.T(u, v + dv), h) for u, h in tri])
        s.box(3.25, 4.4, v - 0.09, v + 0.09, 3.55, 3.72, "accent")
    for u in [x * 0.85 - 4.9 for x in range(11)]:
        s.box(u - 0.06, u + 0.06, -3.15, -2.6, 3.42, 3.58, "accent")  # rafter tails S
        s.box(u - 0.06, u + 0.06, 7.2, 7.75, 3.42, 3.58, "accent")    # rafter tails N
    s.chimney(-1.0, 2.3, 5.6, 8.0, 0.65, mat="accent")            # cement block chimney
    s.band(-5.2, 3.3, -2.6, 7.2, 0, 0.75, mat="accent", off=0.06)  # concrete foundation
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 '1.5-story bungalow: eave 3.7m, front-gable ridge 7.3m; Overture height 6.02m (roof slope).')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 judge fix, pending re-judge"}))
