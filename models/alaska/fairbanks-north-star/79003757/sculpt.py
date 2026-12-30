#!/usr/bin/env python3
"""Wickersham House, Fairbanks (79003757). Evidence: As built 1904: one-story cottage, essentially square floor plan, 720 sq ft total; moved 1967 to Alaskaland; restoration as period home museum, white picket fence/window boxes planned
Match: named Judge James Wickersham House point-in 113.9m2/14.4x9.7m; documented one-story essentially square cottage 720sqft modeled inside, moved to Alaskaland/Pioneer Park 1967. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "79003757"; NAME = 'Wickersham House'
GERS = "64bbf8dc-7b0d-49bc-ac06-ef8dc80da3f0"
ANG = 19.7; EAVE = 3.2; TOTAL = 5.6
WALL = [0.84, 0.82, 0.76, 1]; ROOF = [0.42, 0.4, 0.38, 1]; ACCENT = [0.25, 0.28, 0.3, 1]; TEXTURE = "clapboard"
ANCHOR = (-147.77133354, 64.83852951)
WKB = "0103000000010000000b000000a7e617caae7862c0ea40d653ab3550406d776a89b07862c085645cccaa3550401dcfc2f9af7862c026906d74a9355040dc419193ae7862c0f1790fe1a935504086634cb0ae7862c0d3776d25aa355040fd512f53ae7862c0cd898741aa355040c2acab5dae7862c0085d1d5baa3550400fd7c5c8ad7862c0a366fe87aa355040399b8e00ae7862c0dec3ca0dab355040ee7e7099ae7862c01a3b3cdfaa355040a7e617caae7862c0ea40d653ab355040"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '64bbf8dc-7b0d-49bc-ac06-ef8dc80da3f0', 'version': 2, 'outline': [[-147.7713366, 64.838582], [-147.7715499, 64.8385497], [-147.7714814, 64.8384677], [-147.7713106, 64.8384936], [-147.7713243, 64.8385099], [-147.7712799, 64.8385166], [-147.7712849, 64.8385227], [-147.7712139, 64.8385334], [-147.7712405, 64.8385653], [-147.7713134, 64.8385542], [-147.7713366, 64.838582]]},
]
U0, U1, V0, V1 = -4.3, 4.3, -4.0, 4.0  # main block, footprint UV metres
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
    seg_walls(s, -4.3, 4.3, -4.0, 4.0, 0, 3.2)
    s.roof_gable(-4.3,4.3,-4.0,4.0,3.2,5.8,axis='v',over=0.35)
    # === stage 2: openings/features ===
    for t in [0.25, 0.75]: s.win(((U0,V1),(U1,V1)),t,1.0,1.3,3.0,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U0,V0)),t,1.0,1.3,3.0,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U1,V1)),t,1.0,1.3,3.0,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U0,V1),(U0,V0)),t,1.0,1.3,3.0,'rect')
    # === stage 3: materials/refinement ===
    s.box(1.2,4.3,4.0,5.8,0,0.2,'trim'); [s.column(u,5.6,0,2.9,r=0.11) for u in (1.4,4.1)]; s.box(1.0,4.5,3.9,6.05,2.9,3.15,'roof'); s.win(((-4.3,4.0),(4.3,4.0)),0.68,1.1,0.1,2.5,'door'); s.win(((-4.3,4.0),(4.3,4.0)),0.25,1.5,1.1,2.8,'rect'); s.chimney(2.8,-2.4,4.8,6.2,w=0.55,mat='accent')
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
