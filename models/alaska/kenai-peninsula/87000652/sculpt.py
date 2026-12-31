#!/usr/bin/env python3
"""Seward Depot, Seward (87000652). Evidence: Craftsman railroad depot with freight/baggage and office areas, dormer windows in three banks of three lights, freight doors, shiplap siding, asphalt shingles, painted blue exterior in nomination era Photos: long low depot, broad hip/gable roof with deep eaves, platform canopy, regular windows and freight doors, SEWARD sign on roof
Match: exact-name Seward Depot pool footprint 380m2/37.1x10.3m, 786m from NRHP point; boundary about 100x30ft, footprint too-big, depot modeled inside. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "87000652"; NAME = 'Seward Depot'
GERS = "bab17ccb-79db-4c47-a5bc-7b56312fff9e"
ANG = 26.1; EAVE = 4.4; TOTAL = 7.0
WALL = [0.3, 0.42, 0.55, 1]; ROOF = [0.3, 0.29, 0.28, 1]; ACCENT = [0.88, 0.86, 0.8, 1]; TEXTURE = "clapboard"
ANCHOR = (-149.43879477500002, 60.100720175)
WKB = "01030000000100000005000000b1f3db7c08ae62c04e637b2de80c4e4032c04f660dae62c02ccd5257e30c4e405346b7b90cae62c00ae93a9ee00c4e40b82979d007ae62c0c03e3a75e50c4e40b1f3db7c08ae62c04e637b2de80c4e40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[{'gersId': 'bab17ccb-79db-4c47-a5bc-7b56312fff9e', 'version': 1, 'outline': [[-149.4385361, 60.1008355], [-149.4391357, 60.1006879], [-149.4390534, 60.1006048], [-149.4384539, 60.1007525], [-149.4385361, 60.1008355]]}]
U0, U1, V0, V1 = -15.5, 15.5, -4.6, 4.6  # main block, footprint UV metres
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
    seg_walls(s, -15.5, 15.5, -4.6, 4.6, 0, 4.4)
    s.roof_hip(-15.5,15.5,-4.6,4.6,4.4,7.0,3.07,over=0.35)
    # === stage 2: openings/features ===
    for t in [0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938]: s.win(((U0,V1),(U1,V1)),t,1.0,1.3,3.0,'rect')
    for t in [0.062, 0.188, 0.312, 0.438, 0.562, 0.688, 0.812, 0.938]: s.win(((U1,V0),(U0,V0)),t,1.0,1.3,3.0,'rect')
    for t in [0.25, 0.75]: s.win(((U1,V0),(U1,V1)),t,1.0,1.3,3.0,'rect')
    for t in [0.25, 0.75]: s.win(((U0,V1),(U0,V0)),t,1.0,1.3,3.0,'rect')
    # === stage 3: materials/refinement ===
    s.dormer(-8.0,V1,'N',3.9,w=2.6,h=1.3); s.dormer(0,V1,'N',3.9,w=2.6,h=1.3); s.dormer(8.0,V1,'N',3.9,w=2.6,h=1.3); [s.box(u-1.1,u+1.1,V1-0.05,V1+0.14,0.15,3.1,'accent') for u in (-12.5,12.5)]; s.box(-15.5,15.5,V1,V1+1.8,3.35,3.55,'roof'); [s.column(u,V1+1.65,0,3.35) for u in (-14,-7,0,7,14)]; s.box(-2.7,2.7,2.95,3.18,5.05,5.85,'trim')  # sign board seated into the roof slope
    # === stage 5: judge fix (97ac642f) ===
    # SEWARD lettering: raised block letters on the sign board (front face)
    _L={'S':["111","100","111","001","111"],'E':["111","100","110","100","111"],
        'W':["101","101","101","111","101"],'A':["010","101","111","101","101"],
        'R':["110","101","110","101","101"],'D':["110","101","101","101","110"]}
    for i,ch in enumerate("SEWARD"):
        for r,row in enumerate(_L[ch]):
            for c,bit in enumerate(row):
                if bit=='1':
                    u=-2.45+i*0.82+c*0.2; h=5.68-r*0.14
                    s.box(u,u+0.17,3.18,3.3,h-0.12,h,'accent')
    # strengthened freight doors, front and rear: frames, rails, diagonal braces
    for vv,sgn in ((V1,1),(V0,-1)):
        for u in (-12.5,12.5):
            if sgn<0: s.box(u-1.1,u+1.1,vv-0.14,vv+0.05,0.15,3.1,'accent')
            for h in (0.35,1.55,2.75):
                s.box(u-1.1,u+1.1,vv+sgn*0.14,vv+sgn*0.24,h,h+0.16,'trim')
            s.box(u-0.08,u+0.08,vv+sgn*0.14,vv+sgn*0.24,0.15,3.1,'trim')
            for k in range(4):
                s.box(u-1.0+k*0.5,u-0.45+k*0.5,vv+sgn*0.14,vv+sgn*0.24,0.45+k*0.55,0.72+k*0.55,'trim')
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
