#!/usr/bin/env python3
"""Immaculate Conception Church, Fairbanks (76002278). Evidence: Log church moved across Chena River on ice 1911; major addition 1914; 115 N Cushman St Photos: steep gable nave, tall square tower with open belfry and steep spire + cross at front corner, 2-3 story side/rear addition with regular windows, one-story annex
Match: named Immaculate Conception Parish 460.4m2/34.9x21.6m h~6.5 at 12m; church + 1914 addition modeled inside oversized parish footprint. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "76002278"; NAME = 'Immaculate Conception Church'
GERS = "79a4a822-e08d-46ae-9395-edb796981b7d"
ANG = 96.9; EAVE = 6.4; TOTAL = 17.6
WALL = [0.78, 0.75, 0.68, 1]; ROOF = [0.38, 0.38, 0.37, 1]; ACCENT = [0.2, 0.2, 0.2, 1]; TEXTURE = "clapboard"
ANCHOR = (-147.7216706909091, 64.84534741818182)
WKB = "0103000000010000000c00000029852f02197762c092e7fa3e1c3650401393dc061a7762c02d7eae111c36504005dd5ed2187762c071dea40e17365040d33659fe177762c006cc8d33173650408f537424177762c030794d5917365040e80e07ae177762c0b1db6795193650400a3ce6f2157762c02eb594e2193650408c48145a167762c0451f3d8f1b365040d9c81a9a177762c0e6badf571b365040af777fbc177762c0f2930fe61b365040e795a1e0187762c0454d4fb31b36504029852f02197762c092e7fa3e1c365040"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '79a4a822-e08d-46ae-9395-edb796981b7d', 'version': 3, 'outline': [[-147.7218028, 64.845474], [-147.7219271, 64.8454632], [-147.72178, 64.8451573], [-147.7216789, 64.8451661], [-147.721575, 64.8451751], [-147.7216406, 64.8453115], [-147.7214293, 64.8453299], [-147.7214785, 64.8454321], [-147.7216311, 64.8454189], [-147.7216475, 64.8454528], [-147.7217868, 64.8454407], [-147.7218028, 64.845474]]},
]
U0, U1, V0, V1 = -11, 7, -4.8, 4.8  # main block, footprint UV metres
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
    seg_walls(s, -11, 7, -4.8, 4.8, 0, 6.4)
    s.roof_gable(-11,7,-4.8,4.8,6.4,10.6,axis='u',over=0.35)
    seg_walls(s, 7, 11, -2.4, 2.4, 0, 11.0)
    s.pyramid(9.0,0.0,2.3,2.6999999999999997,11.0,16.5)
    seg_walls(s, -15, -11, -4.8, 4.8, 0, 7.6)
    s.roof_gable(-15,-11,-4.8,4.8,7.6,10.2,axis='v',over=0.35)
    seg_walls(s, -11, 2, 4.8, 8.4, 0, 3.6)
    s.box(-11.25,2.25,4.55,8.65,3.6,4.0,'roof')
    # === stage 2: openings/features ===
    for t in [0.083, 0.25, 0.417, 0.583, 0.75, 0.917]: s.win(((U0,V1),(U1,V1)),t,1.0,2.0,3.7,'rect')
    for t in [0.083, 0.25, 0.417, 0.583, 0.75, 0.917]: s.win(((U1,V0),(U0,V0)),t,1.0,2.0,3.7,'rect')
    for t in [0.25, 0.75]: s.win(((U1,V0),(U1,V1)),t,1.0,2.0,3.7,'rect')
    for t in [0.25, 0.75]: s.win(((U0,V1),(U0,V0)),t,1.0,2.0,3.7,'rect')
    for t in [0.083, 0.25, 0.417, 0.583, 0.75, 0.917]: s.win(((U0,V1),(U1,V1)),t,1.0,5.2,6.9,'rect')
    for t in [0.083, 0.25, 0.417, 0.583, 0.75, 0.917]: s.win(((U1,V0),(U0,V0)),t,1.0,5.2,6.9,'rect')
    for t in [0.25, 0.75]: s.win(((U1,V0),(U1,V1)),t,1.0,5.2,6.9,'rect')
    for t in [0.25, 0.75]: s.win(((U0,V1),(U0,V0)),t,1.0,5.2,6.9,'rect')
    # === stage 3: materials/refinement ===
    [s.column(u,v,9.2,11.0,r=0.12) for u in (7.4,10.6) for v in (-2.0,2.0)]; s.box(8.9,9.1,-0.09,0.09,16.3,17.7,'trim'); s.box(8.55,9.45,-0.07,0.07,17.05,17.2,'trim'); s.win(((11,-2.4),(11,2.4)),0.5,1.4,0.1,2.9,'door'); s.win(((11,-2.4),(11,2.4)),0.5,1.1,5.8,8.4,'gothic'); s.chimney(-13,0,9.4,11.0,w=0.6,mat='accent')
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height 6.505334854125977.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
