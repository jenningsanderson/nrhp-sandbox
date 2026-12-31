#!/usr/bin/env python3
"""Holy Transfiguration of Our Lord Chapel, Ninilchik (78003426). Evidence: Modified cruciform chapel about 20x50ft, white shiplap, dark shingles, 12-light double-hung windows West tower, transept octagonal tower and east end each with onion dome and Orthodox cross; open west porch Photos: white cruciform church, three small onion domes with crosses, dark gable roofs
Match: point-in named Holy Transfiguration of Our Lord footprint 107m2/16.0x10.8m, cruciform plan matches nomination. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "78003426"; NAME = 'Holy Transfiguration of Our Lord Chapel'
GERS = "26ce3a9e-8fea-476f-b092-a254127f6496"
ANG = 146.8; EAVE = 4.3; TOTAL = 10.6
WALL = [0.9, 0.89, 0.85, 1]; ROOF = [0.32, 0.33, 0.34, 1]; ACCENT = [0.2, 0.22, 0.24, 1]; TEXTURE = "clapboard"
ANCHOR = (-151.6652538666667, 60.05023035)
WKB = "0103000000010000000d000000b7ad77c949f562c0a4ef24d86e064e40aaa0fda34af562c0c7d9740470064e4089be71084bf562c09eea35e26e064e40e9c946314af562c063be17ba6d064e4060877b764af562c0da22c4f06c064e40ef7211df49f562c0ab8aba206c064e403a025da049f562c03f30ecd56c064e401f11532249f562c0e64647286c064e40ff1a5aae48f562c0759fd2776d064e40ef8cb62a49f562c00f4af3226e064e405e96c0f748f562c0f7bf6db76e064e40a52b7d8d49f562c0fdd8c9856f064e40b7ad77c949f562c0a4ef24d86e064e40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[{'gersId': '26ce3a9e-8fea-476f-b092-a254127f6496', 'version': 1, 'outline': [[-151.6652572, 60.0502577], [-151.6653614, 60.0502935], [-151.6654093, 60.0502589], [-151.6653067, 60.0502236], [-151.6653397, 60.0501996], [-151.6652675, 60.0501748], [-151.6652376, 60.0501964], [-151.6651775, 60.0501757], [-151.6651222, 60.0502157], [-151.6651815, 60.0502361], [-151.6651572, 60.0502538], [-151.6652286, 60.0502784], [-151.6652572, 60.0502577]]}]
U0, U1, V0, V1 = -5.5, 5.8, -3.0, 3.0  # main block, footprint UV metres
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
    seg_walls(s, -5.5, 5.8, -3.0, 3.0, 0, 4.3)
    s.roof_gable(-5.5,5.8,-3.0,3.0,4.3,6.9,axis='u',over=0.35)
    seg_walls(s, -1.2, 1.8, -5.2, 5.2, 0, 4.3)
    s.roof_gable(-1.2,1.8,-5.2,5.2,4.3,6.7,axis='v',over=0.35)
    seg_walls(s, -8.8, -5.5, -2.0, 2.0, 0, 5.8)
    s.roof_hip(-8.8,-5.5,-2.0,2.0,5.8,7.6,1.1,over=0.35)
    seg_walls(s, 5.8, 7.0, -2.0, 2.0, 0, 3.8)
    s.roof_gable(5.8,7.0,-2.0,2.0,3.8,5.6,axis='u',over=0.35)
    # === stage 2: openings/features ===
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((U0,V1),(U1,V1)),t,1.0,1.5,3.5,'gothic')
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((U1,V0),(U0,V0)),t,1.0,1.5,3.5,'gothic')
    for t in [0.5]: s.win(((U1,V0),(U1,V1)),t,1.0,1.5,3.5,'gothic')
    for t in [0.5]: s.win(((U0,V1),(U0,V0)),t,1.0,1.5,3.5,'gothic')
    # === stage 3: materials/refinement ===
    s.cyl(-7.15,0,1.05,7.3,8.2,mat='wall',seg=8); s.cone(-7.15,0,1.25,8.2,9.5,mat='roof',seg=8); s.box(-7.22,-7.08,-0.07,0.07,9.5,10.6,'trim'); s.box(-7.4,-6.9,-0.05,0.05,10.15,10.28,'trim'); s.cyl(0.3,0,1.0,6.5,7.4,mat='wall',seg=8); s.cone(0.3,0,1.2,7.4,8.7,mat='roof',seg=8); s.box(0.23,0.37,-0.07,0.07,8.7,9.8,'trim'); s.box(0.05,0.55,-0.05,0.05,9.35,9.48,'trim'); s.cyl(6.3,0,0.8,5.4,6.1,mat='wall',seg=8); s.cone(6.3,0,0.95,6.1,7.2,mat='roof',seg=8); s.box(6.24,6.36,-0.06,0.06,7.2,8.1,'trim'); s.win(((-8.8,2.0),(-8.8,-2.0)),0.5,1.1,0.15,2.7,'door'); s.box(-9.6,-8.8,-2.0,2.0,2.9,3.1,'roof'); [s.column(-9.5,v,0,2.9) for v in (-1.8,1.8)]
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
