#!/usr/bin/env python3
"""Loussac--Sogn Building, Anchorage (98000567). Evidence: About 100x140ft 3-story Art Moderne reinforced-concrete building, entrance on west D St short side, dark green ceramic tile base 3ft1in, shops on both street sides Angled store windows on 5th Ave, horizontal window bands with spandrels/string courses, narrow vertical-line panels Photos: pale 3-story Moderne block, horizontal window bands, corner storefronts, entrance tower with name panel
Match: exact-name Loussac-Sogn Building pool footprint 1144m2/41.3x32.0m, h9.92 at 425 D St, 1131m from NRHP point; near-point Rowan Pacific Rim candidate is a different building and was rejected; flagged unsure-match for distance. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "98000567"; NAME = 'Loussac--Sogn Building'
GERS = "299d2008-b964-45d3-bc49-8659fc0c8c2b"
ANG = 94.8; EAVE = 10.0; TOTAL = 11.6
WALL = [0.84, 0.82, 0.77, 1]; ROOF = [0.48, 0.47, 0.45, 1]; ACCENT = [0.16, 0.32, 0.27, 1]; TEXTURE = "stucco"
ANCHOR = (-149.88888428, 61.217825340000005)
WKB = "0103000000010000000600000089c6246d74bc62c0e9ae3610dc9b4e40380884e76fbc62c042b28009dc9b4e40f64608ea6fbc62c081199d3de19b4e4067ba320370bc62c07e2fcf94e79b4e407184567174bc62c07e2fcf94e79b4e4089c6246d74bc62c0e9ae3610dc9b4e40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[{'gersId': '299d2008-b964-45d3-bc49-8659fc0c8c2b', 'version': 3, 'outline': [[-149.8892122, 61.2176533], [-149.8886602, 61.2176525], [-149.8886614, 61.2178113], [-149.8886734, 61.2180048], [-149.8892142, 61.2180048], [-149.8892122, 61.2176533]]}]
U0, U1, V0, V1 = -20.0, 20.0, -15.5, 12.0  # main block, footprint UV metres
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
    seg_walls(s, -20.0, 20.0, -15.5, 12.0, 0, 10.0)
    s.box(-20.25,20.25,-15.75,12.25,10.0,10.9,'roof')
    # === stage 2: openings/features ===
    for t in [0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95]: s.win(((U0,V1),(U1,V1)),t,1.0,4.3,6.0,'rect')
    for t in [0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95]: s.win(((U1,V0),(U0,V0)),t,1.0,4.3,6.0,'rect')
    for t in [0.083, 0.25, 0.417, 0.583, 0.75, 0.917]: s.win(((U1,V0),(U1,V1)),t,1.0,4.3,6.0,'rect')
    for t in [0.083, 0.25, 0.417, 0.583, 0.75, 0.917]: s.win(((U0,V1),(U0,V0)),t,1.0,4.3,6.0,'rect')
    for t in [0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95]: s.win(((U0,V1),(U1,V1)),t,1.0,7.5,9.2,'rect')
    for t in [0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95]: s.win(((U1,V0),(U0,V0)),t,1.0,7.5,9.2,'rect')
    for t in [0.083, 0.25, 0.417, 0.583, 0.75, 0.917]: s.win(((U1,V0),(U1,V1)),t,1.0,7.5,9.2,'rect')
    for t in [0.083, 0.25, 0.417, 0.583, 0.75, 0.917]: s.win(((U0,V1),(U0,V0)),t,1.0,7.5,9.2,'rect')
    # === stage 3: materials/refinement ===
    s.box(U0-0.7,U0+0.7,-3.2,3.2,0,11.6,'wall'); s.win(((U0-0.7,-3.2),(U0-0.7,3.2)),0.5,1.9,0.1,3.3,'door'); s.box(U0-0.88,U0-0.68,-2.2,2.2,7.6,9.2,'trim'); s.band(U0,U1,V0,V1,0,0.95,mat='accent',off=0.12); [s.band(U0,U1,V0,V1,h,h+0.28,mat='accent',off=0.09) for h in (3.55,6.75,9.65)]; [s.win(((U0,V1),(U1,V1)),t,2.2,0.85,3.3) for t in (0.12,0.3,0.5,0.7,0.88)]
    # === stage 5: judge fix (97ac642f) ===
    # shopfronts with awnings on the long street side (5th Ave front already glazed)
    for t in (0.12,0.3,0.5,0.7,0.88):
        s.win(((U1,V0),(U0,V0)),t,2.2,0.85,3.3)
    for (vv,sgn) in ((V1,1),(V0,-1)):
        for i in range(5):
            u=-15.2+i*7.6
            for k in range(3):  # stepped sloped awning
                s.box(u-1.5,u+1.5,vv+sgn*(0.15+k*0.42),vv+sgn*(0.57+k*0.42),3.62-k*0.24,3.78-k*0.24,'accent')
    # angled store windows: triangular display bays at both front corners
    s.prism([(-19.6,V1),(-16.6,V1),(-18.1,V1+1.05)],0.85,3.3,mat='accent')
    s.prism([(16.6,V1),(19.6,V1),(18.1,V1+1.05)],0.85,3.3,mat='accent')
    # spandrel panels between upper windows, both long sides
    for (vv,sgn) in ((V1,1),(V0,-1)):
        for (h0,h1) in ((3.55,4.28),(6.75,7.48)):
            for i in range(9):
                u=-16.0+i*4.0
                s.box(u-0.85,u+0.85,vv+sgn*0.03,vv+sgn*0.15,h0,h1,'accent')
    # entrance tower: vertical fins + canopy so it reads as a tower, not a slab
    for v in (-2.6,-0.9,0.9,2.6):
        s.box(U0-0.95,U0-0.68,v-0.22,v+0.22,0,11.6,'accent')
    s.box(U0-2.1,U0-0.6,-2.0,2.0,3.45,3.7,'roof')
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height 9.919642448425293.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
