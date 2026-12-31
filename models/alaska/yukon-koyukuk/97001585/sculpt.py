#!/usr/bin/env python3
"""Sourdough Inn, Fort Yukon (97001585). Evidence: Balloon-frame three-story building ~24x48ft; shiplap siding; corrugated galvanized metal roof; gable roof with central wall dormers each side, third floor under gable False front with flagpole extending ~12ft above it, mounted between two windows; rear addition two-story, extends ~15ft beyond building length, 24ft wide
Match: nearest footprint 114.2m2/13.1x8.7m at 5.2m; documented 24x48ft three-story inn + two-story rear addition extending ~15ft (total ~19.2m long) exceeds footprint length: too-small, inn compressed to footprint. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "97001585"; NAME = 'Sourdough Inn'
GERS = "b9b4b77b-1c93-4df5-b630-84e962f03f5e"
ANG = 65.7; EAVE = 7.6; TOTAL = 11.5
WALL = [0.8, 0.76, 0.68, 1]; ROOF = [0.55, 0.57, 0.56, 1]; ACCENT = [0.25, 0.24, 0.22, 1]; TEXTURE = "clapboard"
ANCHOR = (-145.270770675, 66.563303075)
WKB = "010300000001000000050000001da8f864aa2862c0647d5e4c0ea45040528a0c61ab2862c09ade0f890ca45040c1f572e9a92862c0f4401a040ca4504071c394eda82862c0883fd4c70da450401da8f864aa2862c0647d5e4c0ea45040"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'b9b4b77b-1c93-4df5-b630-84e962f03f5e', 'version': 1, 'outline': [[-145.2708001, 66.5633727], [-145.2709203, 66.5632651], [-145.2707412, 66.5632334], [-145.2706211, 66.5633411], [-145.2708001, 66.5633727]]},
]
U0, U1, V0, V1 = -6.5, 3.4, -3.65, 3.65  # main block, footprint UV metres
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
    seg_walls(s, -6.5, 3.4, -3.65, 3.65, 0, 7.6)
    s.roof_gable(-6.5,3.4,-3.65,3.65,7.6,9.3,axis='u',over=0.35)  # stage5: lower total height
    seg_walls(s, 3.4, 8.6, -3.65, 3.65, 0, 5.6)  # stage5: documented length, overhangs too-small footprint (flagged)
    s.roof_gable(3.4,8.6,-3.65,3.65,5.6,7.4,axis='u',over=0.35)
    # === stage 2: openings/features ===
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((U0,V1),(U1,V1)),t,1.0,1.3,3.0,'rect')
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((U1,V0),(U0,V0)),t,1.0,1.3,3.0,'rect')
    for t in [0.25, 0.75]: s.win(((U1,V0),(U1,V1)),t,1.0,1.3,3.0,'rect')
    for t in [0.25, 0.75]: s.win(((U0,V1),(U0,V0)),t,1.0,1.3,3.0,'rect')
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((U0,V1),(U1,V1)),t,1.0,4.1,5.8,'rect')
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((U1,V0),(U0,V0)),t,1.0,4.1,5.8,'rect')
    for t in [0.25, 0.75]: s.win(((U1,V0),(U1,V1)),t,1.0,4.1,5.8,'rect')
    for t in [0.25, 0.75]: s.win(((U0,V1),(U0,V0)),t,1.0,4.1,5.8,'rect')
    # === stage 3: materials/refinement ===
    s.box(-6.85,-6.5,-3.85,3.85,0,8.8,'wall'); s.box(-6.9,-6.45,-4.0,4.0,8.8,9.12,'trim'); s.box(-6.72,-6.6,-0.06,0.06,9.05,11.5,'trim'); s.dormer(-1.5,3.65,'N',7.4,w=1.6,h=1.7,depth=1.4); s.dormer(-1.5,-3.65,'S',7.4,w=1.6,h=1.7,depth=1.4); s.win(((-6.85,-3.85),(-6.85,3.85)),0.5,1.3,0.1,2.7,'door'); s.win(((-6.85,-3.85),(-6.85,3.85)),0.3,1.0,7.0,8.6,'rect'); s.win(((-6.85,-3.85),(-6.85,3.85)),0.7,1.0,7.0,8.6,'rect')

    # stage 5: regular rear-addition bays; wall dormers carry the
    # third-floor double window (text), no third side row
    for t in (0.2,0.5,0.8):
        s.win(((3.4,3.65),(8.6,3.65)),t,0.95,1.3,3.0,'rect')
        s.win(((8.6,-3.65),(3.4,-3.65)),t,0.95,1.3,3.0,'rect')
        s.win(((3.4,3.65),(8.6,3.65)),t,0.95,3.9,5.4,'rect')
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 fix applied; pending independent re-judge"}))
