#!/usr/bin/env python3
"""Mission Church, Arctic Village (77001578). Evidence: Log church originally 17x17ft, extended to ~17x26ft rectangular; vestibule extended upward to ~25ft bell tower; added room 12x8ft; medium gable roof Photo: horizontal log walls, open belfry stage under pyramidal cap with finial cross, door in tower base and side wall
Match: named Mission Church, point-in-footprint, 81.8m2/13.1x6.2m, score 115; documented log church ~17x26ft + vestibule extended to ~25ft bell tower + 12x8ft added room fits footprint. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "77001578"; NAME = 'Mission Church'
GERS = "9d324536-4ecb-4305-82b0-335ea2f190f1"
ANG = 42.6; EAVE = 3.2; TOTAL = 8.0
WALL = [0.45, 0.36, 0.26, 1]; ROOF = [0.38, 0.34, 0.3, 1]; ACCENT = [0.16, 0.13, 0.1, 1]; TEXTURE = "log"
ANCHOR = (-145.53834805, 68.12895420000001)
WKB = "01030000000100000005000000190a33c8383162c0d3e2e71a4108514009efbc9e393162c0024ddfc6410851404a1d2e833b3162c074f45377400851405938a4ac3a3162c0458a5ccb3f085140190a33c8383162c0d3e2e71a41085140"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '9d324536-4ecb-4305-82b0-335ea2f190f1', 'version': 1, 'outline': [[-145.5381814, 68.1289737], [-145.5382837, 68.1290147], [-145.5385147, 68.1289347], [-145.5384124, 68.1288937], [-145.5381814, 68.1289737]]},
]
U0, U1, V0, V1 = -6.5, 3.6, -2.6, 2.6  # main block, footprint UV metres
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
    seg_walls(s, -6.5, 3.6, -2.6, 2.6, 0, 3.2)
    s.roof_gable(-6.5,3.6,-2.6,2.6,3.2,5.0,axis='u',over=0.35)
    seg_walls(s, 3.6, 6.5, -1.7, 1.7, 0, 4.6)  # stage5: solid vestibule only to belfry sill
    s.pyramid(5.05,0.0,1.85,2.05,6.05,7.3)  # stage5: shallower cap over OPEN belfry
    seg_walls(s, -6.5, -3.4, -3.1, -1.2, 0, 2.5)
    s.roof_shed_v(-6.5,-3.4,-3.1,-1.2,2.5,3.1,over=0.25)
    # === stage 2: openings/features ===
    for t in [0.167, 0.5, 0.833]: s.win(((U0,V1),(U1,V1)),t,1.0,1.3,3.0,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U0,V0)),t,1.0,1.3,3.0,'rect')
    for t in [0.5]: s.win(((U1,V0),(U1,V1)),t,1.0,1.3,3.0,'rect')
    for t in [0.5]: s.win(((U0,V1),(U0,V0)),t,1.0,1.3,3.0,'rect')
    # === stage 3: materials/refinement ===
    [s.column(u,v,4.6,6.05,r=0.15) for u in (3.85,6.25) for v in (-1.45,1.45)]; s.box(4.85,5.25,-0.2,0.2,5.15,5.75,'accent'); s.rail(((3.85,1.45),(6.25,1.45)),4.65,5.25,n=5); s.rail(((3.85,-1.45),(6.25,-1.45)),4.65,5.25,n=5); s.box(4.97,5.13,-0.08,0.08,7.25,8.0,'trim'); s.box(4.78,5.32,-0.06,0.06,7.62,7.74,'trim'); s.win(((6.5,-1.7),(6.5,1.7)),0.5,1.0,0.1,2.3,'door'); s.win(((-6.5,2.6),(3.6,2.6)),0.82,1.0,0.1,2.2,'door')

    # stage 5: open belfry stage on four corner posts with bell and
    # rails (photo), total height lowered 9.4 -> 8.0 m (~25 ft tower).
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 fix applied; pending independent re-judge"}))
