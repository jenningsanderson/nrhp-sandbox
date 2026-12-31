#!/usr/bin/env python3
"""Slaven, Frank, Roadhouse, Eagle (87001202). Evidence: 21x21x19ft two-story log portion + 16ft-deep two-story frame addition enclosing former overhang; arctic entry at south gable; two windows each level flanking south doorway
Match: no candidates near NRHP point; reassigned named Slaven's Roadhouse footprint 114m2/13.6x8.4m at -143.12274,65.35042 (~750m from NRHP point, near McGregor point; NRHP points appear offset) by name convergence; documented two-story log+frame roadhouse modeled inside. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "87001202"; NAME = 'Slaven, Frank, Roadhouse'
GERS = "4aa8dad5-27b4-4655-a2a9-fe2558ed1cf3"
ANG = 94.1; EAVE = 5.8; TOTAL = 7.6
WALL = [0.45, 0.36, 0.26, 1]; ROOF = [0.38, 0.34, 0.3, 1]; ACCENT = [0.16, 0.13, 0.1, 1]; TEXTURE = "log"
ANCHOR = (-143.122735975, 65.350415125)
WKB = "01030000000100000005000000daf4b1ccece361c033dbba406e5650400f780547eee361c080a6142a6e565040d48d661beee361c0bdc799266c565040ba5adda0ece361c0a59cd43c6c565040daf4b1ccece361c033dbba406e565040"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '4aa8dad5-27b4-4655-a2a9-fe2558ed1cf3', 'version': 1, 'outline': [[-143.1226562, 65.3504793], [-143.1228366, 65.3504739], [-143.1228158, 65.350351], [-143.1226353, 65.3503563], [-143.1226562, 65.3504793]]},
]
U0, U1, V0, V1 = -6.4, 0.0, -3.2, 3.2  # main block, footprint UV metres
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
    seg_walls(s, -6.4, 0.0, -3.2, 3.2, 0, 5.8)
    s.roof_gable(-6.4,0.0,-3.2,3.2,5.8,7.6,axis='u',over=0.35)
    seg_walls(s, 0.0, 4.9, -3.2, 3.2, 0, 5.4, mat='trim')  # stage5: frame addition siding distinct from log
    s.roof_gable(0.0,4.9,-3.2,3.2,5.4,7.0,axis='u',over=0.35)
    # === stage 2: openings/features ===
    for t in [0.167, 0.5, 0.833]: s.win(((U0,V1),(U1,V1)),t,1.0,1.2,2.9,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U0,V0)),t,1.0,1.2,2.9,'rect')
    for t in [0.25, 0.75]: s.win(((U1,V0),(U1,V1)),t,1.0,1.2,2.9,'rect')
    for t in [0.25, 0.75]: s.win(((U0,V1),(U0,V0)),t,1.0,1.2,2.9,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U0,V1),(U1,V1)),t,1.0,4.0,5.7,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U0,V0)),t,1.0,4.0,5.7,'rect')
    for t in [0.25, 0.75]: s.win(((U1,V0),(U1,V1)),t,1.0,4.0,5.7,'rect')
    for t in [0.25, 0.75]: s.win(((U0,V1),(U0,V0)),t,1.0,4.0,5.7,'rect')
    # === stage 3: materials/refinement ===
    seg_walls(s,-7.35,-6.4,-1.05,1.05,0,2.55,mat='trim'); s.roof_gable(-7.35,-6.4,-1.05,1.05,2.55,3.25,axis='u',over=0.22); s.win(((-7.35,-1.05),(-7.35,1.05)),0.5,1.0,0.08,2.25,'door'); s.steps(((-7.35,-1.05),(-7.35,1.05)),0.5,w=1.4,top=0.3,n=2); s.chimney(-3,0,6.8,8.3,w=0.6,mat='accent')

    # stage 5: log courses on log block, siding lines on frame addition,
    # addition windows both levels (exterior unverifiable from cache)
    [s.band(-6.4,0.0,-3.2,3.2,h,h+0.08,mat='accent',off=0.04) for h in (0.9,1.8,2.7,3.6,4.5)]
    [s.band(0.0,4.9,-3.2,3.2,h,h+0.06,mat='wall',off=0.04) for h in (0.9,1.8,2.7,3.6,4.5)]
    for h0,h1 in ((1.2,2.9),(4.0,5.7)):
        for t in (0.25,0.5,0.75):
            s.win(((0.0,3.2),(4.9,3.2)),t,0.9,h0,h1,'rect')
            s.win(((4.9,-3.2),(0.0,-3.2)),t,0.9,h0,h1,'rect')
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 fix applied; pending independent re-judge"}))
