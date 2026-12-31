#!/usr/bin/env python3
"""Puhl House, Palmer (91000777). Evidence: 'one-story log building, rectangular, measures 35 x 25 ft, rectangular entry vestibule on west side; roofs rolled asphalt; open eaves, rafter ends, plain fascia; full-round saddle-notched logs, oakum chinking' 'most windows large 6/6 multi-pane double-hung in plain wide frames; original four-plank colony door on south side' Photo p.1: horizontal log walls, dark gable roof, paired windows flanking south door, gable-end windows
Match: nearest candidate 400m2/33.5x15.2m at 10m vs documented 35x25ft log house (81m2): footprint too-big/merged farmstead, documented house modeled inside it; 180m2 candidate at 39m rejected as farther. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "91000777"; NAME = 'Puhl House'
GERS = "cb61b92f-16db-4822-9405-1b7b5acc94f0"
ANG = 0.4; EAVE = 3.1; TOTAL = 5.4
WALL = [0.52, 0.42, 0.32, 1]; ROOF = [0.3, 0.29, 0.28, 1]; ACCENT = [0.85, 0.83, 0.78, 1]; TEXTURE = "log"
ANCHOR = (-149.1365797, 61.6107749875)
WKB = "01030000000100000009000000ad37c53e5ca462c0a72ecf392ece4e4033c8b83d5ca462c0ac2d86bc2fce4e40a2b3716961a462c0d0a744c82fce4e401c237e6a61a462c030b6b52a2ece4e407e5358a960a462c0063708292ece4e40a8d205ab60a462c0851ca55c2bce4e40472701205da462c0496018552bce4e401ea8531e5da462c0d1ad7c3b2ece4e40ad37c53e5ca462c0a72ecf392ece4e40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'cb61b92f-16db-4822-9405-1b7b5acc94f0', 'version': 1, 'outline': [[-149.1362604, 61.6107857], [-149.1362599, 61.6108318], [-149.1368911, 61.6108332], [-149.1368916, 61.6107839], [-149.1367995, 61.6107837], [-149.1368003, 61.6106983], [-149.1363678, 61.6106974], [-149.136367, 61.6107859], [-149.1362604, 61.6107857]]},
]
U0, U1, V0, V1 = -5.3, 5.3, -3.8, 3.8  # main block, footprint UV metres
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
    seg_walls(s, -5.3, 5.3, -3.8, 3.8, 0, 3.1)
    s.roof_gable(-5.3,5.3,-3.8,3.8,3.1,5.4,axis='u',over=0.35)
    seg_walls(s, -7.3, -5.3, -1.5, 1.5, 0, 2.7)
    s.roof_gable(-7.3,-5.3,-1.5,1.5,2.7,4.0,axis='u',over=0.35)
    # === stage 2: openings/features ===
    for t in [0.24, 0.76]: s.win(((U0,V1),(U1,V1)),t,1.0,1.1,2.7,'rect')  # flanking door
    for t in [0.24, 0.76]: s.win(((U1,V0),(U0,V0)),t,1.0,1.1,2.7,'rect')
    s.win(((U1,V0),(U1,V1)),0.5,0.9,1.2,2.6,'rect')
    s.win(((U0,V1),(U0,V0)),0.5,0.9,1.2,2.6,'rect')
    # === stage 5 fix (judge HELD 3.5/2.5/3.0/3.5/2.0 = 2.90): two south windows flanking colony door (centre overlap removed), undocumented chimney removed, gable-end windows 2->1/end; footprint too-big kept ===
    # === stage 3: materials/refinement (as amended by stage 5) ===
    s.win(((U0,V1),(U1,V1)),0.5,1.05,0.15,2.5,'door'); s.brackets(((U0,V1+0.25),(U1,V1+0.25)),3.05,n=8)  # chimney removed (undocumented)
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 fix; pending re-judge; footprint too-big"}))
