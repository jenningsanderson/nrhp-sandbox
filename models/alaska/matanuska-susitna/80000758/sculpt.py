#!/usr/bin/env python3
"""Wasilla Elementary School, Wasilla (80000758). Evidence: 'one-room rectangular, wood-framed gable-roofed building, approximately 22 ft. x 36 ft... white-painted horizontal siding, trim and gable-end brackets... wood windows are horizontal sliding sash' Photo p.1: white siding, dark gable roof, door with glass panel on long wall, windows boarded/shaded
Match: nearest candidate 606m2/39.5x15.2m at 6m vs documented 22x36ft (73m2) one-room school moved to historic park 1979: footprint too-big/merged park complex, documented school modeled inside it. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "80000758"; NAME = 'Wasilla Elementary School'
GERS = "aa3483b1-23cd-4b21-9e64-bcbef5198f8a"
ANG = 0.0; EAVE = 3.3; TOTAL = 5.3
WALL = [0.88, 0.87, 0.83, 1]; ROOF = [0.34, 0.33, 0.32, 1]; ACCENT = [0.18, 0.2, 0.22, 1]; TEXTURE = "clapboard"
ANCHOR = (-149.4399168, 61.5818302)
WKB = "010300000001000000050000003615f3bd10ae62c0088ac4a97bca4e40158843db16ae62c0df0a17a87bca4e404b28d8da16ae62c034492c2977ca4e406cb587bd10ae62c05ec8d92a77ca4e403615f3bd10ae62c0088ac4a97bca4e40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'aa3483b1-23cd-4b21-9e64-bcbef5198f8a', 'version': 1, 'outline': [[-149.4395437, 61.5818989], [-149.4402901, 61.5818987], [-149.4402899, 61.5817615], [-149.4395435, 61.5817617], [-149.4395437, 61.5818989]]},
]
U0, U1, V0, V1 = -5.5, 5.5, -3.3, 3.3  # main block, footprint UV metres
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
    seg_walls(s, -5.5, 5.5, -3.3, 3.3, 0, 3.3)
    s.roof_gable(-5.5,5.5,-3.3,3.3,3.3,5.3,axis='u',over=0.35)
    # === stage 2: openings/features ===
    for t in [0.167, 0.5, 0.833]: s.win(((U0,V1),(U1,V1)),t,1.35,1.5,2.65,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U0,V0)),t,1.35,1.5,2.65,'rect')
    for t in [0.5]: s.win(((U1,V0),(U1,V1)),t,1.35,1.5,2.65,'rect')
    for t in [0.5]: s.win(((U0,V1),(U0,V0)),t,1.35,1.5,2.65,'rect')
    # === stage 5 fix (judge HELD 3.5/3.0/3.0/3.5/1.5 = 2.90): horizontal sliding-sash proportions (wider/shorter 1.35w, 1.5-2.65, proud mid-rail); placement in merged park outline unverified, footprint too-big kept ===
    # === stage 3: materials/refinement (as amended by stage 5) ===
    s.win(((U0,V1),(U1,V1)),0.32,1.05,0.15,2.5,'door'); s.brackets(((5.5,-3.3),(5.5,3.3)),3.25,n=3); s.brackets(((-5.5,3.3),(-5.5,-3.3)),3.25,n=3); s.steps(((U0,V1),(U1,V1)),0.32,w=1.8,top=0.35,n=2)
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 fix; pending re-judge; footprint too-big"}))
