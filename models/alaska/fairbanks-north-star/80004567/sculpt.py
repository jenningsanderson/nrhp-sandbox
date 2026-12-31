#!/usr/bin/env python3
"""Joslin, Falcon, House, Fairbanks (80004567). Evidence: 2.5-story frame, shiplap drop siding, medium hip roof boxed eaves, hipped-gable dormer; single-story east room + north wing 5.5x6.4m; screened porch 6x2.4m; facade 15.8m incl. garage; concrete chimney
Match: nearest footprint 181.6m2/20.4x12.7m at 0.5m; documented 2.5-story frame house + east room/north wing/screened porch fits. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "80004567"; NAME = 'Joslin, Falcon, House'
GERS = "1f6ac4a4-56d1-4bec-95c9-7db763df12f2"
ANG = 129.7; EAVE = 6.4; TOTAL = 9.4
WALL = [0.8, 0.76, 0.68, 1]; ROOF = [0.4, 0.39, 0.37, 1]; ACCENT = [0.3, 0.3, 0.32, 1]; TEXTURE = "clapboard"
ANCHOR = (-147.7302370625, 64.8429988625)
WKB = "010300000001000000090000007acd06f45d7762c0592b7f63f43550400baa57db5e7762c0a6dc3301f53550404c09771d607762c03ce75dabf335504053e9279c5d7762c0550152f6f1355040b9f9ebba5c7762c03ceaf9e4f23550407791f8cb5d7762c04e0d349ff33550406e39f29b5d7762c0fa53f4d1f3355040fc9419255e7762c04dc57c2ff43550407acd06f45d7762c0592b7f63f4355040"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '1f6ac4a4-56d1-4bec-95c9-7db763df12f2', 'version': 1, 'outline': [[-147.7302189, 64.8430413], [-147.7303292, 64.8430789], [-147.7304828, 64.8429974], [-147.730177, 64.8428932], [-147.7300696, 64.8429501], [-147.7301998, 64.8429945], [-147.7301769, 64.8430066], [-147.7302423, 64.8430289], [-147.7302189, 64.8430413]]},
]
U0, U1, V0, V1 = -7.9, 7.9, -5.2, 5.2  # main block, footprint UV metres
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
    seg_walls(s, -7.9, 7.9, -5.2, 5.2, 0, 6.4)
    s.roof_hip(-7.9,7.9,-5.2,5.2,6.4,9.4,3.47,over=0.35)
    seg_walls(s, 7.9, 10.8, -3.2, 3.2, 0, 3.2)
    s.roof_hip(7.9,10.8,-3.2,3.2,3.2,4.8,0.97,over=0.35)
    # === stage 2: openings/features ===
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(((U0,V1),(U1,V1)),t,1.0,1.4,3.0999999999999996,'rect')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(((U1,V0),(U0,V0)),t,1.0,1.4,3.0999999999999996,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U1,V1)),t,1.0,1.4,3.0999999999999996,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U0,V1),(U0,V0)),t,1.0,1.4,3.0999999999999996,'rect')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(((U0,V1),(U1,V1)),t,1.0,4.6,6.3,'rect')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(((U1,V0),(U0,V0)),t,1.0,4.6,6.3,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U1,V1)),t,1.0,4.6,6.3,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U0,V1),(U0,V0)),t,1.0,4.6,6.3,'rect')
    # === stage 3: materials/refinement ===
    s.dormer(0,3.4,'N',6.2,w=1.8,h=1.6,depth=1.6); s.box(-3,3,5.2,7.6,0,0.2,'trim'); [s.column(u,7.4,0,2.9,r=0.10) for u in (-2.8,0,2.8)]; s.box(-3.3,3.3,5.1,7.85,2.9,3.15,'roof'); s.win(((-7.9,5.2),(7.9,5.2)),0.42,1.1,0.1,2.5,'door'); s.chimney(4.5,-2,8.4,10.2,w=0.65,mat='accent')
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
