#!/usr/bin/env python3
"""Anchorage City Hall, Anchorage (80000745). Evidence: Cast-concrete 2-story city hall, main block 54x78ft plus front projection 8x32ft pedimented, round-arch doorway with fanlight, dentil cornices, simulated rustication, west fire wing 35x35ft plus 35ft extension Photo: white classical block, pedimented center projection, arched door, regular windows
Match: named Historic City Hall footprint 598m2/45.3x17.6m at 2.8m, h8.21, merged with west fire wing; documented main block + projection + fire wing modeled inside. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "80000745"; NAME = 'Anchorage City Hall'
GERS = "4827450c-948e-43e8-8b1b-b9057a2f53b8"
ANG = 3.8; EAVE = 7.2; TOTAL = 9.6
WALL = [0.88, 0.87, 0.83, 1]; ROOF = [0.46, 0.45, 0.43, 1]; ACCENT = [0.22, 0.24, 0.26, 1]; TEXTURE = "stucco"
ANCHOR = (-149.89256696363637, 61.2182163909091)
WKB = "0103000000010000000c0000006094a0bf90bc62c0681c8fbeee9b4e406120634994bc62c086634cb0ee9b4e401f5fe74b94bc62c0ff8bb15deb9b4e4038f350808dbc62c034153d4beb9b4e40be83447f8dbc62c09f211cb3ec9b4e400253bc808dbc62c01432a193ef9b4e404636a15a8ebc62c06e35eb8cef9b4e40cfd4905d8ebc62c0f09d3d3cf09b4e40b36785d88fbc62c0de605e36f09b4e400458e4d78fbc62c00828c3a7ef9b4e40da03adc090bc62c0206a91a3ef9b4e406094a0bf90bc62c0681c8fbeee9b4e40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[{'gersId': '4827450c-948e-43e8-8b1b-b9057a2f53b8', 'version': 3, 'outline': [[-149.8926695, 61.2182234], [-149.8931014, 61.2182217], [-149.8931026, 61.2181203], [-149.8922731, 61.2181181], [-149.8922726, 61.218161], [-149.8922733, 61.2182488], [-149.8923772, 61.218248], [-149.8923786, 61.2182689], [-149.8925593, 61.2182682], [-149.892559, 61.2182512], [-149.89267, 61.2182507], [-149.8926695, 61.2182234]]}]
U0, U1, V0, V1 = -8.0, 12.0, -7.0, 5.0  # main block, footprint UV metres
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
    seg_walls(s, -8.0, 12.0, -7.0, 5.0, 0, 7.2)
    s.box(-8.25,12.25,-7.25,5.25,7.2,8.0,'roof')
    pass  # end projection removed stage 5; pediment centred on front
    seg_walls(s, -28.5, -8.0, -10.5, 2.0, 0, 6.2)
    s.box(-28.75,-7.75,-10.75,2.25,6.2,6.9,'roof')
    # === stage 2: openings/features ===
    for t in [0.08, 0.92]: s.win(((U0,V1),(U1,V1)),t,1.0,1.3,3.0,'rect')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(((U1,V0),(U0,V0)),t,1.0,1.3,3.0,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U1,V1)),t,1.0,1.3,3.0,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U0,V1),(U0,V0)),t,1.0,1.3,3.0,'rect')
    for t in [0.08, 0.92]: s.win(((U0,V1),(U1,V1)),t,1.0,4.8,6.5,'rect')
    for t in [0.1, 0.3, 0.5, 0.7, 0.9]: s.win(((U1,V0),(U0,V0)),t,1.0,4.8,6.5,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U1,V1)),t,1.0,4.8,6.5,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U0,V1),(U0,V0)),t,1.0,4.8,6.5,'rect')
    # === stage 3: materials/refinement ===
    pass  # pyramid cap removed stage 5; s.band(U0,U1,V0,V1,6.9,7.35,mat='accent',off=0.12); s.band(U0,U1,V0,V1,0,1.1,mat='accent',off=0.08); [s.win(((-28.5,2.0),(-8.0,2.0)),t,1.2,1.3,3.0) for t in (0.25,0.5,0.75)]
    # === stage 5: judge fix (97ac642f) ===
    # CENTRED 8x32 ft pedimented front projection (was at the end, pyramid-capped)
    seg_walls(s,-2.9,6.9,V1,V1+2.45,0,7.2)
    s.roof_gable(-2.9,6.9,V1-0.15,V1+2.45,7.2,9.35,axis='v',over=0.22)  # true triangular pediment
    s.win(((-2.9,V1+2.45),(6.9,V1+2.45)),0.5,1.9,0.1,3.3,'door')          # round-arch entry
    s.win(((-2.9,V1+2.45),(6.9,V1+2.45)),0.5,1.7,3.45,4.6,'arch')         # fanlight
    for t in (0.18,0.82):
        s.win(((-2.9,V1+2.45),(6.9,V1+2.45)),t,1.0,1.3,3.0)
        s.win(((-2.9,V1+2.45),(6.9,V1+2.45)),t,1.0,4.8,6.5)
    s.win(((-2.9,V1+2.45),(6.9,V1+2.45)),0.5,1.0,5.2,6.7)
    # dentil cornice + simulated rustication lines on the main block
    for i in range(26):
        u=U0+0.3+i*0.78; s.box(u,u+0.36,V1+0.02,V1+0.24,6.62,6.9,'trim')
    for h in (1.9,3.7,5.5):
        s.band(U0,U1,V0,V1,h,h+0.14,mat='accent',off=0.06)
    # fire wing in documented proportions: 35 ft wing + 35 ft extension, lower
    s.box(-18.7,-18.45,-10.7,2.2,0,6.35,'accent')               # seam between wing/extension
    seg_walls(s,-28.5,-18.7,-10.5,2.0,5.35,5.4); s.box(-28.75,-18.45,-10.75,2.25,5.4,5.95,'roof')
    for t in (0.18,0.42,0.66,0.9):
        s.win(((-28.5,2.0),(-8.0,2.0)),t,1.05,3.9,5.35)
        s.win(((-8.0,-10.5),(-28.5,-10.5)),t,1.05,1.3,3.0)
    s.win(((-18.7,2.0),(-8.0,2.0)),0.5,2.6,0.1,3.5,'arch')      # fire apparatus door
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height 8.207924842834473.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
