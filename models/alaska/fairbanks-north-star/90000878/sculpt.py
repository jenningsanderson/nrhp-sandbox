#!/usr/bin/env python3
"""Lacey Street Theatre, Fairbanks (90000878). Evidence: Three-story reinforced concrete Art Deco, built-up roof, stepped-back design, incised horizontal lines; lot ~53x90ft; all windows/doors within 53ft of south end of facade
Match: point-in-footprint 2216.1m2/55.7x47.6m h~8.1 merged downtown block; documented theatre on ~53x90ft lot modeled inside. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "90000878"; NAME = 'Lacey Street Theatre'
GERS = "9bae5781-2d43-47cd-997f-d0a18585f2ee"
ANG = 16.1; EAVE = 11.5; TOTAL = 18.1
WALL = [0.82, 0.8, 0.75, 1]; ROOF = [0.45, 0.45, 0.44, 1]; ACCENT = [0.2, 0.22, 0.25, 1]; TEXTURE = "concrete"
ANCHOR = (-147.71838615, 64.84377565)
WKB = "01030000000100000007000000efa42a12f87662c0fe1b6aca04365040411a040c017762c01cae7a650336504050357a35007762c048c9062dff3550406f51c13cff7662c07d97ad50ff3550409b5434d6fe7662c078e0ad3dfd355040238216b7f67662c08ad2399afe355040efa42a12f87662c0fe1b6aca04365040"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '9bae5781-2d43-47cd-997f-d0a18585f2ee', 'version': 2, 'outline': [[-147.7177821, 64.8440424], [-147.7188778, 64.8439573], [-147.7187755, 64.8436997], [-147.7186569, 64.8437082], [-147.718608, 64.8435816], [-147.7176166, 64.8436647], [-147.7177821, 64.8440424]]},
]
U0, U1, V0, V1 = -8.1, 8.1, -13.7, 13.7  # main block, footprint UV metres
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
    seg_walls(s, -8.1, 8.1, -13.7, 13.7, 0, 11.5)
    s.box(-8.35,8.35,-13.95,13.95,11.5,12.0,'roof')
    seg_walls(s, -6.5, 6.5, -13.7, 2.5, 0, 13.2)
    s.box(-6.75,6.75,-13.95,2.75,13.2,13.7,'roof')
    # === stage 2: openings/features ===
    for t in []: s.win(((U0,V1),(U1,V1)),t,1.0,2.0,3.7,'rect')
    for t in []: s.win(((U1,V0),(U0,V0)),t,1.0,2.0,3.7,'rect')
    for t in [0.08, 0.2, 0.32]: s.win(((U1,V0),(U1,V1)),t,1.0,2.0,3.7,'rect')  # stage5: openings concentrated at south end
    for t in [0.68, 0.8, 0.92]: s.win(((U0,V1),(U0,V0)),t,1.0,2.0,3.7,'rect')
    for t in []: s.win(((U0,V1),(U1,V1)),t,1.0,5.6,7.3,'rect')
    for t in []: s.win(((U1,V0),(U0,V0)),t,1.0,5.6,7.3,'rect')
    for t in [0.08, 0.2, 0.32]: s.win(((U1,V0),(U1,V1)),t,1.0,5.6,7.3,'rect')
    for t in [0.68, 0.8, 0.92]: s.win(((U0,V1),(U0,V0)),t,1.0,5.6,7.3,'rect')
    for t in []: s.win(((U0,V1),(U1,V1)),t,1.0,9.2,10.899999999999999,'rect')
    for t in []: s.win(((U1,V0),(U0,V0)),t,1.0,9.2,10.899999999999999,'rect')
    for t in [0.08, 0.2, 0.32]: s.win(((U1,V0),(U1,V1)),t,1.0,9.2,10.9,'rect')
    for t in [0.68, 0.8, 0.92]: s.win(((U0,V1),(U0,V0)),t,1.0,9.2,10.9,'rect')
    # === stage 3: materials/refinement ===
    [s.band(-8.1,8.1,-13.7,13.7,h,h+0.28,mat='trim',off=0.08) for h in (3.8,7.4,11.0)]; [s.win(((-8.1,-13.7),(8.1,-13.7)),t,1.4,0.1,3.2,'door') for t in (0.3,0.5,0.7)]; [s.win(((-8.1,-13.7),(8.1,-13.7)),t,1.1,h,h+1.8,'rect') for t in (0.2,0.4,0.6,0.8) for h in (5.6,9.2)]; s.box(-5.2,5.2,-15.3,-13.6,3.35,3.85,'trim'); s.box(-5.2,5.2,-15.35,-15.05,3.0,3.9,'accent'); [s.box(u-0.16,u+0.16,-15.1,-14.85,3.02,3.2,'trim') for u in (-4,-2,0,2,4)]  # stage5: marquee slab+fascia+soffit lights

    # stage 5: stepped-back Art Deco south facade -- piers stepping
    # up to a central fin tower with vertical sign strip (photo)
    for u,h in ((-7.6,12.6),(-5.4,13.6),(-3.2,14.8),(3.2,14.8),(5.4,13.6),(7.6,12.6)):
        s.box(u-0.55,u+0.55,-14.15,-13.55,0,h,'trim')
    s.box(-1.05,1.05,-14.5,-13.3,0,16.4,'wall')
    s.box(-0.8,0.8,-14.55,-13.45,16.4,17.5,'wall')
    s.box(-0.95,0.95,-14.65,-13.35,17.5,18.1,'trim')
    s.box(-0.32,0.32,-14.78,-14.5,3.9,17.3,'accent')
    [s.box(-0.42,0.42,-14.8,-14.52,h,h+0.22,'trim') for h in (6,9,12,15)]
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height 8.06960678100586.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 fix applied; pending independent re-judge"}))
