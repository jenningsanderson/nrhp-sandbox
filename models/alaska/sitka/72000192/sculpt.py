#!/usr/bin/env python3
"""Alaska Native Brotherhood Hall, Sitka (72000192). Evidence: 'Approximately 40 x 60 feet... wood frame... two stories and an attic. The front [gable]' 'tin covered medium gable roof overhangs all four surfaces'; paired double-hung windows, central double-leaf entry in recessed surround Photo 1975: steep front gable, two-story front with paired windows, long side elevation to pier
Match: named ANB Hall point-in-footprint, but 490m2/32x15m vs documented 40x60ft (223m2): footprint merges hall+pier/additions; documented block modeled inside footprint. Origin = footprint anchor.Stage 5 fix: hall raised on six rows of piles under the rear half plus pier deck/edge rail and pier piles over water, front-gable entry end with recessed double doors, surround, steps and gable/eave brackets, paired side windows, two-tone siding band; documented 40x60 ft kept, not inflated to 490 m2; proud openings, panelized walls, wall baseColorFactor; too-big kept. PENDING RE-JUDGE.
"""
import math, sys
from pathlib import Path

REF = "72000192"; NAME = 'Alaska Native Brotherhood Hall'
GERS = "8971e50a-26d4-414a-b51b-4301885205f7"
ANG = 44.7; EAVE = 8.0; TOTAL = 11.0
WALL = [0.8, 0.76, 0.68, 1]; ROOF = [0.55, 0.57, 0.58, 1]; ACCENT = [0.16, 0.18, 0.2, 1]; TEXTURE = "siding"
ANCHOR = (-135.34123184999999, 57.0506831)
WKB = "01030000000100000005000000e55bc41ce9ea60c0195f0f817e864c404150c994eaea60c0f306f3b281864c40bcaa58a1edea60c0a39641107b864c4060b65329ecea60c0c9ee5dde77864c40e55bc41ce9ea60c0195f0f817e864c40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '8971e50a-26d4-414a-b51b-4301885205f7', 'version': 1, 'outline': [[-135.3409561, 57.0507356], [-135.3411354, 57.0508331], [-135.3415076, 57.0506306], [-135.3413283, 57.0505331], [-135.3409561, 57.0507356]]},
]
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



install_panelization(Builder, [True, 1.7])  # stage 5: panelized walls (painter-sort)

def proud_windows(s, centre=(0, 0)):
    """Stage 5: openings as shallow proud boxes offset outward; flat polys
    were diagonal-clipped by centroid-sorted (painter) renderers."""
    orig = s.win
    def win(seg, t, w, h0, h1, kind="rect", mat="accent"):
        if kind not in ("rect", "door", "gothic", "arch"):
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
        def tri(half, off, hb, hh, m):
            a = (cu - tu*half + nu*off, cv - tv*half + nv*off)
            b = (cu + tu*half + nu*off, cv + tv*half + nv*off)
            cc = (cu + nu*off, cv + nv*off)
            s.B.g.triangle(m, P(s.T(*a), hb), P(s.T(*b), hb), P(s.T(*cc), hh))
        if kind in ("gothic", "arch"):
            spring = h1 - w * (0.55 if kind == "gothic" else 0.5)
            bx(w/2 + 0.14, 0.03, 0.09, h0 - 0.07, spring + 0.07, "trim")
            bx(w/2, 0.09, 0.09, h0, spring, mat)
            bx(0.035, 0.17, 0.03, h0, spring + w*0.25, "trim")
            tri(w/2 + 0.14, 0.12, spring + 0.07, h1 + 0.12, "trim")
            tri(w/2, 0.18, spring, h1, mat)
            return
        bx(w/2 + 0.09, 0.03, 0.09, h0 - 0.07, h1 + 0.07, "trim")
        bx(w/2, 0.09, 0.09, h0, h1, mat)
        bx(0.035, 0.17, 0.03, h0, h1, "trim")
        if kind == "rect":
            bx(w/2, 0.17, 0.03, (h0+h1)/2 - 0.035, (h0+h1)/2 + 0.035, "trim")
    s.win = win

def lathe(s, u, v, prof, mat="roof", seg=16):
    """Lathed dome profile [(radius, height), ...] (stage 5)."""
    cx, cy = s.T(u, v)
    for (r0, h0), (r1, h1) in zip(prof, prof[1:]):
        s.B.g.cylinder(mat, [cx, h0, -cy], r0, h1 - h0, segments=seg, radius_top=r1)

def cross(s, u, v, h0, h1, three=False):
    s.box(u-0.07, u+0.07, v-0.07, v+0.07, h0, h1, "trim")
    s.box(u-0.42, u+0.42, v-0.06, v+0.06, h1-0.55, h1-0.4, "trim")
    if three:
        s.box(u-0.28, u+0.28, v-0.06, v+0.06, h1-0.22, h1-0.1, "trim")
        s.box(u-0.3, u+0.3, v-0.06, v+0.06, h0+0.18, h0+0.3, "trim")

def quad_uv(s, pts, mat):
    s.B.g.quad(mat, *[P(s.T(u, v), h) for u, v, h in pts])

def tri_uv(s, pts, mat):
    s.B.g.triangle(mat, *[P(s.T(u, v), h) for u, v, h in pts])

def build():
    s = UVSculptor(PTS, T, _th); proud_windows(s, centre=(0, 0))
    # Stage 5: documented 40x60 ft hall raised on piles over water at rear,
    # front-gable entry end, pier deck; NOT inflated to 490 m2 outline.
    seg_walls(s, -9.1, 9.1, -6.1, 6.1, 1.6, 8.0)
    s.roof_gable(-9.1, 9.1, -6.1, 6.1, 8.0, 11.0, axis='u', over=0.45)
    s.box(-9.3, 9.3, -6.3, 6.3, 1.35, 1.65, "accent")             # floor skirt
    s.band(-9.1, 9.1, -6.1, 6.1, 1.65, 3.1, mat='trim', off=0.04)  # two-tone siding
    # Six rows of piles under rear half + pier piles (over water).
    for u in (0.0, 1.8, 3.6, 5.4, 7.2, 9.0):
        for v in (-5.2, -2.6, 0.0, 2.6, 5.2):
            s.column(u, v, -1.4, 1.45, r=0.15, mat="accent")
    for u in (-8.6, -5.5, -2.5):                                  # front bearers
        for v in (-5.2, 0.0, 5.2):
            s.column(u, v, 0.0, 1.45, r=0.15, mat="accent")
    s.box(9.1, 13.0, -6.1, 6.1, 1.3, 1.6, "trim")                 # pier/boardwalk deck
    for u in (10.5, 12.6):
        for v in (-5.2, -2.6, 0.0, 2.6, 5.2):
            s.column(u, v, -1.4, 1.35, r=0.15, mat="accent")
    s.rail(((13.0,-6.1),(13.0,6.1)), 1.6, 2.5, n=13)              # pier edge rail
    # Paired windows on long sides, both floors.
    for seg in (((-9.1,6.1),(9.1,6.1)), ((9.1,-6.1),(-9.1,-6.1))):
        for c in (0.18, 0.42, 0.66, 0.88):
            for d in (-0.028, 0.028):
                s.win(seg, c+d, 0.85, 2.7, 4.5)
                s.win(seg, c+d, 0.85, 5.7, 7.4)
    # Front gable end: recessed double entry, paired windows, attic light,
    # gable brackets under overhanging eaves.
    s.box(-9.45, -9.1, -1.5, 1.5, 1.6, 4.6, "trim")               # entry surround
    s.win(((-9.1,6.1),(-9.1,-6.1)), 0.5, 1.7, 1.7, 4.3, 'door')
    s.steps(((-9.1,6.1),(-9.1,-6.1)), 0.5, w=2.4, top=1.6, n=5)
    for t in (0.18, 0.82):
        s.win(((-9.1,6.1),(-9.1,-6.1)), t, 1.0, 2.7, 4.5)
        s.win(((-9.1,6.1),(-9.1,-6.1)), t, 1.0, 5.7, 7.4)
    s.win(((-9.1,6.1),(-9.1,-6.1)), 0.5, 1.0, 8.6, 10.0)
    s.brackets(((-9.5,-5.8),(-9.5,5.8)), 8.0, n=9)
    s.brackets(((-9.1,6.45),(9.1,6.45)), 8.0, n=13)
    s.brackets(((9.1,-6.45),(-9.1,-6.45)), 8.0, n=13)
    s.win(((9.1,-6.1),(9.1,6.1)), 0.5, 1.2, 1.7, 4.2, 'door')     # pier door
    s.chimney(6, 0, 9.6, 11.4)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height 11.0.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 judge fix, pending re-judge; footprint too-big"}))
