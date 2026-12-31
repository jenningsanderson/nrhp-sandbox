#!/usr/bin/env python3
"""Thomas, George C., Memorial Library, Fairbanks (72001542). Evidence: Square log structure; hip roof over wide gallery on north and east; six log columns Photos: low hip roof with eyebrow dormer, wraparound gallery on log posts, large windows, chimney
Match: nearest footprint 884.5m2/31.1x28.7m h~5.3 at 2.2m, too-big (lot/complex trace); documented square log library with hip roof over wide gallery north+east on six log columns modeled inside. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "72001542"; NAME = 'Thomas, George C., Memorial Library'
GERS = "4f40451a-8a9f-40bc-bfed-57f15118fe51"
ANG = 173.6; EAVE = 3.4; TOTAL = 6.4
WALL = [0.45, 0.36, 0.26, 1]; ROOF = [0.38, 0.34, 0.3, 1]; ACCENT = [0.16, 0.13, 0.1, 1]; TEXTURE = "log"
ANCHOR = (-147.7314028, 64.849692475)
WKB = "01030000000100000005000000580fa9b3647762c086a28a2c63365040233aba006a7762c0325c78b963365040a37d079a6a7762c0b791578c5f365040d852f64c657762c0d537d5ff5e365040580fa9b3647762c086a28a2c63365040"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '4f40451a-8a9f-40bc-bfed-57f15118fe51', 'version': 2, 'outline': [[-147.7310427, 64.8498031], [-147.7316898, 64.8498367], [-147.7317629, 64.8495818], [-147.7311158, 64.8495483], [-147.7310427, 64.8498031]]},
]
U0, U1, V0, V1 = -5.5, 5.5, -5.5, 3.0  # main block, footprint UV metres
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
    seg_walls(s, -5.5, 5.5, -5.5, 3.0, 0, 3.4)
    s.roof_hip(-5.5,5.5,-5.5,3.0,3.4,6.0,2.83,over=0.35)
    # === stage 2: openings/features ===
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((U0,V1),(U1,V1)),t,1.0,1.3,3.0,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U0,V0)),t,1.0,1.3,3.0,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U1,V1)),t,1.0,1.3,3.0,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U0,V1),(U0,V0)),t,1.0,1.3,3.0,'rect')
    # === stage 3: materials/refinement ===
    s.box(-5.5,8.0,3.0,5.8,0,0.2,'trim'); s.box(5.5,8.0,-5.5,3.0,0,0.2,'trim'); [s.column(u,5.55,0,3.15,r=0.15) for u in (-5.2,-3.0,-0.8,1.4,3.6,5.8,7.7)]; [s.column(7.75,v,0,3.15,r=0.15) for v in (-5.2,-3.4,-1.6,0.2,2.0,3.0)]; s.roof_shed_v(-5.5,8.0,3.0,5.8,3.55,3.05,over=0.3); s.roof_shed_u(5.5,8.0,-5.5,3.0,3.55,3.05,over=0.3)  # stage5: sloped gallery roofs; s.dormer(0,1.2,'N',4.6,w=2.2,h=0.9,depth=1.2); s.win(((-5.5,3.0),(5.5,3.0)),0.5,1.3,0.1,2.6,'door'); s.chimney(-2.6,-1.4,4.7,6.9,w=0.55,mat='accent')  # stage5: chimney seated on hip slope

    # stage 5: gallery rails between log columns
    s.rail(((-5.2,5.55),(7.7,5.55)),0.25,0.95,n=12)
    s.rail(((7.75,-5.2),(7.75,3.0)),0.25,0.95,n=8)
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height 5.256748199462891.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 fix applied; pending independent re-judge"}))
