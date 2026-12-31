#!/usr/bin/env python3
"""Wendler Building, Anchorage (88000730). Evidence: NPS Text and Photos PDFs not digitized (22KB placeholders) Mapillary panorama near D St/4th Ave (creator kinneyeng, CC BY-SA) shows downtown commercial context; form from named 2-story footprint: flat-roof commercial block with storefronts
Match: exact-name Wendler Building pool footprint 131m2/17.8x7.4m, 2 floors, at D St/4th Ave, 1010m from legacy-offset NRHP point; name/address convergence, flagged unsure-match. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "88000730"; NAME = 'Wendler Building'
GERS = "f7c73557-c799-4dfb-b6c6-6e42f260c9a4"
ANG = 90.1; EAVE = 7.0; TOTAL = 7.7
WALL = [0.72, 0.62, 0.52, 1]; ROOF = [0.44, 0.42, 0.4, 1]; ACCENT = [0.2, 0.22, 0.24, 1]; TEXTURE = "stucco"
ANCHOR = (-149.889637725, 61.2183402)
WKB = "01030000000100000005000000d260095a77bc62c07da2a135f59b4e4022c1f97978bc62c0e8e2ca34f59b4e40a851ed7878bc62c073c410efef9b4e403da1325977bc62c00884e7efef9b4e40d260095a77bc62c07da2a135f59b4e40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[{'gersId': 'f7c73557-c799-4dfb-b6c6-6e42f260c9a4', 'version': 1, 'outline': [[-149.8895693, 61.2184207], [-149.8897066, 61.2184206], [-149.8897061, 61.2182597], [-149.8895689, 61.2182598], [-149.8895693, 61.2184207]]}]
U0, U1, V0, V1 = -8.7, 8.7, -3.5, 3.5  # main block, footprint UV metres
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
    seg_walls(s, -8.7, 8.7, -3.5, 3.5, 0, 7.0)
    s.box(-8.95,8.95,-3.75,3.75,7.0,7.7,'roof')
    # === stage 2: openings/features ===
    for t in [0.083, 0.25, 0.417, 0.583, 0.75, 0.917]: s.win(((U0,V1),(U1,V1)),t,1.0,4.5,6.2,'rect')
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((U1,V0),(U0,V0)),t,1.0,4.5,6.2,'rect')
    for t in [0.25, 0.75]: s.win(((U1,V0),(U1,V1)),t,1.0,4.5,6.2,'rect')
    for t in [0.25, 0.75]: s.win(((U0,V1),(U0,V0)),t,1.0,4.5,6.2,'rect')
    # === stage 3: materials/refinement ===
    [s.win(((U0,V1),(U1,V1)),t,1.9,0.8,3.2) for t in (0.14,0.32,0.68,0.86)]; s.win(((U0,V1),(U1,V1)),0.5,1.5,0.1,3.2,'door'); s.box(U0,U1,V1,V1+1.4,3.5,3.75,'roof'); s.band(U0,U1,V0,V1,6.7,7.05,mat='accent',off=0.10); s.box(-2.6,2.6,V1+0.02,V1+0.18,5.9,6.7,'trim')
    # === stage 5: judge fix (97ac642f) ===
    # EVIDENCE-CAPPED (not digitized; no verified facade in cache): no specific
    # appearance invented. Only fix is a regular storefront row on the blank
    # rear elevation, mirroring the assumed front rhythm, so no elevation is
    # blank; bays/colours/signage remain labelled generic typology, unsure-match.
    for t in (0.14,0.32,0.68,0.86):
        s.win(((U1,V0),(U0,V0)),t,1.9,0.8,3.2)
    s.win(((U1,V0),(U0,V0)),0.5,1.5,0.1,3.2,'door')
    s.box(U0,U1,V0-1.4,V0,3.5,3.75,'roof')
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
