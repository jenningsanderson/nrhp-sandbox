#!/usr/bin/env python3
"""Sts. Sergius and Herman of Valaam Church, English Bay (80004587). Evidence: Nomination Text/Photos PDFs fetched for this ref excerpt the Spruce Island chapel (KOD-196), not English Bay; not quoted as this building Footprint shape: main block with narrower west vestibule; Orthodox church typology: gable roof, cupola/onion dome with cross Mapillary panorama search at site returned no coverage (2026-12-30)
Match: nearest candidate 140m2/15.6x10.4m at 6.5m, main block + narrower west vestibule shape consistent with Orthodox church; identity assumptive and nomination PDFs excerpt a different component, flagged unsure-match. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "80004587"; NAME = 'Sts. Sergius and Herman of Valaam Church'
GERS = "909afbca-bddb-4aa8-9c23-bf5f115bff54"
ANG = 163.1; EAVE = 4.3; TOTAL = 10.2
WALL = [0.88, 0.87, 0.82, 1]; ROOF = [0.34, 0.35, 0.36, 1]; ACCENT = [0.2, 0.22, 0.24, 1]; TEXTURE = "clapboard"
ANCHOR = (-151.9215999625, 59.3564297)
WKB = "010300000001000000090000005bb395977cfd62c0aa543f259dad4d4038afa01f7cfd62c0256ab3fb9fad4d400445e2d47dfd62c0b4942c27a1ad4d40e9222af97dfd62c0ccc28d4aa0ad4d4078503f5e7efd62c00de02d90a0ad4d40d4a6a0917efd62c05b3bf6589fad4d40720635327efd62c002dc87179fad4d406f264b527efd62c0203dea549ead4d405bb395977cfd62c0aa543f259dad4d40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[{'gersId': '909afbca-bddb-4aa8-9c23-bf5f115bff54', 'version': 1, 'outline': [[-151.921459, 59.3563582], [-151.9214018, 59.3564448], [-151.9216103, 59.3564805], [-151.9216276, 59.3564542], [-151.9216758, 59.3564625], [-151.9217003, 59.3564254], [-151.9216548, 59.3564176], [-151.9216701, 59.3563944], [-151.921459, 59.3563582]]}]
U0, U1, V0, V1 = -0.5, 10.0, -4.9, 4.9  # main block, footprint UV metres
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
    seg_walls(s, -0.5, 10.0, -4.9, 4.9, 0, 4.3)
    s.roof_gable(-0.5,10.0,-4.9,4.9,4.3,7.1,axis='u',over=0.35)
    seg_walls(s, -5.2, -0.5, -2.6, 2.6, 0, 3.5)
    s.roof_gable(-5.2,-0.5,-2.6,2.6,3.5,5.6,axis='u',over=0.35)
    # === stage 2: openings/features ===
    for t in [0.167, 0.5, 0.833]: s.win(((U0,V1),(U1,V1)),t,1.0,1.5,3.5,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U0,V0)),t,1.0,1.5,3.5,'rect')
    for t in [0.5]: s.win(((U1,V0),(U1,V1)),t,1.0,1.5,3.5,'rect')
    for t in [0.5]: s.win(((U0,V1),(U0,V0)),t,1.0,1.5,3.5,'rect')
    # === stage 3: materials/refinement ===
    s.cyl(6.5,0,1.05,6.7,7.7,mat='wall',seg=8); s.cone(6.5,0,1.3,7.7,9.1,mat='roof',seg=8); s.box(6.43,6.57,-0.07,0.07,9.1,10.2,'trim'); s.box(6.25,6.75,-0.05,0.05,9.65,9.78,'trim'); s.win(((-5.2,2.6),(-5.2,-2.6)),0.5,1.1,0.15,2.7,'door'); s.box(-6.0,-5.2,-2.2,2.2,2.85,3.05,'roof'); [s.column(-5.9,v,0,2.85) for v in (-2.0,2.0)]
    # === stage 5: judge fix (97ac642f) ===
    # EVIDENCE-CAPPED: cached excerpt is the Spruce Island chapel, not this
    # English Bay building; Mapillary has no coverage. No appearance invented:
    # pointed-arch openings (unverified specificity) replaced with plain tall
    # rectangles above; massing/cupola remain labelled typology only, pending
    # English Bay-specific nomination pages/photos. Unsure-match kept.
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
