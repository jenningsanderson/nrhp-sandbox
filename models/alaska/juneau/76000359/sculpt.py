#!/usr/bin/env python3
"""Alaska Governor's Mansion, Juneau (76000359). Evidence: Section 7
(1913 newspaper description quoted) + Photos. Two-and-a-half story frame
structure over full cellar, approx 58x60 ft, principal exposure south/east
with broad terrace and two-story pillared porch/balcony at centre, entrance
northeast under smaller pillared porch. Point-in footprint (221m2,
21.8x13.1m) is narrower than documented, flagged wrong-shape. Origin = anchor.Stage 5 fix: near-square documented plan inside elongated footprint; commanding paired-pillar two-storey colonnade; 3 SE dormers + flagstaff; proud openings, wall baseColorFactor. PENDING RE-JUDGE.
"""
import math, sys
from pathlib import Path

REF = "76000359"; NAME = "Alaska Governor's Mansion"
GERS = "fc23e489-6395-485e-bf58-8ece8f3b5fba"
ANG = 8; EAVE = 7.6; TOTAL = 10.8
WALL = [0.9, 0.88, 0.83, 1]; ROOF = [0.34, 0.33, 0.34, 1]; ACCENT = [0.22, 0.24, 0.27, 1]; TEXTURE = "clapboard"
ANCHOR = (-134.4166129, 58.302329375)
WKB = "01030000000100000005000000de41470654cd60c0cd36dcecb4264d408335296056cd60c027ca94c5b3264d402195bd0056cd60c0cf76966ab0264d403b3f202b53cd60c0bd056dcdb1264d40de41470654cd60c0cd36dcecb4264d40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'fc23e489-6395-485e-bf58-8ece8f3b5fba', 'version': 1, 'outline': [[-134.4165069, 58.3023964], [-134.4167939, 58.3023612], [-134.4167484, 58.3022588], [-134.4164024, 58.3023011], [-134.4165069, 58.3023964]]},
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
    s = UVSculptor(PTS, T, _th); proud_windows(s, centre=(0, -1))
    # Stage 5: documented approx. 58x60 ft near-square plan fitted INSIDE
    # the elongated footprint u[-10,11.8] v[-6.6,6.5] instead of stretching
    # to it: main block 13.0 x 10.0 m, south terrace + two-storey
    # colonnade in the remaining depth, NE entry porch to the east.
    seg_walls(s, -6.5, 6.5, -6.2, 3.8, 0, EAVE)
    s.roof_hip(-6.5, 6.5, -6.2, 3.8, EAVE, TOTAL, inset=4.6, over=0.55)
    s.box(-6.5, 6.5, 3.8, 6.4, 0, 0.7, "trim")                   # south terrace, full length
    s.box(-2.3, 2.3, 3.8, 6.4, 7.25, 7.65, "roof")               # colonnade roof (central third)
    s.box(-2.3, 2.3, 3.8, 6.4, 3.95, 4.25, "trim")               # balcony floor
    s.box(6.5, 9.2, 0.4, 3.8, 0, 0.6, "trim")                    # NE entry porch deck
    s.roof_shed_u(6.5, 9.4, 0.2, 4.0, 3.9, 3.5, over=0.25)
    # Openings
    south = ((-6.5, 3.8), (6.5, 3.8))
    for f in (1.3, 4.6):
        for tt in (0.12, 0.28, 0.72, 0.88):
            s.win(south, tt, 1.25, f, f + 2.1)
        s.win(south, 0.5, 1.9, f, f + 2.2)                       # centre French doors
    north = ((6.5, -6.2), (-6.5, -6.2))
    for f in (1.3, 4.6):
        for tt in (0.16, 0.38, 0.62, 0.84):
            s.win(north, tt, 1.2, f, f + 2.0)
    for seg in (((6.5, 3.8), (6.5, -6.2)), ((-6.5, -6.2), (-6.5, 3.8))):
        for f in (1.3, 4.6):
            for tt in (0.3, 0.7):
                s.win(seg, tt, 1.2, f, f + 2.0)
    s.win(((6.5, 3.8), (6.5, -6.2)), 0.22, 1.5, 0.7, 3.4, "door")  # NE entrance
    # Three peaked dormers on the south-east slope (documented); central
    # dormer carried the flagstaff. North dormers were inferred - dropped.
    for u in (-4.2, 0.0, 4.2):
        s.dormer(u, 3.6, "N", 7.9, w=1.5, h=1.5, depth=1.8)
    s.cyl(0.0, 3.1, 0.05, 9.6, 12.6, mat="trim", seg=6)          # flagstaff, central dormer
    # Colonnade: four pillars paired two-and-two at the outside corners
    # (Section 7), full two-storey height, commanding scale.
    for u in (-2.05, -1.5, 1.5, 2.05):
        s.column(u, 6.1, 0.7, 7.25, r=0.30)
        s.box(u - 0.42, u + 0.42, 5.68, 6.52, 6.85, 7.25, "trim")  # capitals
    s.rail(((-2.3, 6.3), (2.3, 6.3)), 4.25, 5.2, n=12)          # balcony rail
    s.rail(((-6.5, 6.3), (-2.3, 6.3)), 0.7, 1.6, n=10)          # terrace rail W
    s.rail(((2.3, 6.3), (6.5, 6.3)), 0.7, 1.6, n=10)            # terrace rail E
    for v in (0.7, 3.5):
        s.column(8.95, v, 0.6, 3.55, r=0.17)
    s.steps(((6.5, 3.8), (6.5, 0.4)), 0.5, w=2.2, top=0.6, n=3)
    s.band(-6.5, 6.5, -6.2, 3.8, 0, 0.85, mat="accent", off=0.07)  # concrete cellar walls
    s.band(-6.5, 6.5, -6.2, 3.8, 7.05, 7.6, mat="trim", off=0.11)  # cornice
    s.chimney(-4.2, -1.2, 9.2, 11.6, 0.8, mat="accent")
    s.chimney(4.2, -1.2, 9.2, 11.6, 0.8, mat="accent")
    return s

SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 '2.5 stories over cellar: eave 7.6m, hip ridge 10.8m. No Overture height.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 judge fix, pending re-judge; footprint wrong-shape"}))
