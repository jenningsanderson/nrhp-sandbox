#!/usr/bin/env python3
"""Kulis Hangar 1, Building 3, Anchorage (100003385). Evidence: 1959 hangar 176x157ft, 48ft tall, 3.5-story, slightly gabled membrane roof, gal-bestos cladding, huge folding doors on north 1963 two-story west lean-to full depth with grouped 1/1 windows Photos placeholder; form from Section 7 description
Match: point-in candidate 3240m2/67.2x57.4m vs documented hangar 176x157ft plus 1963 west lean-to: footprint too-big, documented hangar modeled inside. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "100003385"; NAME = 'Kulis Hangar 1, Building 3'
GERS = "400a7c2d-04b0-49d6-9b42-e7d00480ed4b"
ANG = 88.2; EAVE = 11.8; TOTAL = 14.6
WALL = [0.62, 0.64, 0.63, 1]; ROOF = [0.5, 0.52, 0.52, 1]; ACCENT = [0.2, 0.24, 0.28, 1]; TEXTURE = "siding"
ANCHOR = (-149.97253576315788, 61.16544170526316)
WKB = "01030000000100000014000000598baaba22bf62c0d943561234954e40170caeb923bf62c0c806770c34954e408c48b9a023bf62c0c438c9a024954e409f1edb3220bf62c0b82eebb424954e40d2b0732e20bf62c0830df4f521954e405e32e94a1fbf62c0008bfcfa21954e40e4c2dc491fbf62c054d10e6e21954e402c4a647a1dbf62c0e38bf67821954e40a9c76c7f1dbf62c0643090b124954e403a8b28371bbf62c01d6a25be24954e40b61f3a4e1bbf62c07adff8da33954e40fb7b84f51abf62c0391e7ddd33954e4075eb90f61abf62c03e09c78734954e40f2dbc6551bbf62c0158a198634954e406c4bd3561bbf62c0cd7bf72235954e40a05225ca1ebf62c0d985d50e35954e40b612ba4b22bf62c0e58fb3fa34954e402153e34a22bf62c0980c118134954e40099b4bbb22bf62c0d9cd8c7e34954e40598baaba22bf62c0d943561234954e40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[{'gersId': '400a7c2d-04b0-49d6-9b42-e7d00480ed4b', 'version': 1, 'outline': [[-149.9729894, 61.1656516], [-149.973111, 61.1656509], [-149.9730991, 61.1651803], [-149.9726805, 61.1651827], [-149.9726784, 61.1650989], [-149.9725699, 61.1650995], [-149.9725694, 61.1650827], [-149.9723484, 61.165084], [-149.9723508, 61.1651823], [-149.9720722, 61.1651838], [-149.9720832, 61.165645], [-149.9720409, 61.1656453], [-149.9720414, 61.1656656], [-149.9720868, 61.1656654], [-149.9720873, 61.1656841], [-149.9725085, 61.1656817], [-149.9729365, 61.1656793], [-149.9729361, 61.1656648], [-149.9729897, 61.1656645], [-149.9729894, 61.1656516]]}]
U0, U1, V0, V1 = -26.8, 26.8, -23.9, 23.9  # main block, footprint UV metres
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
    seg_walls(s, -26.8, 26.8, -23.9, 23.9, 0, 11.8)
    s.roof_gable(-26.8,26.8,-23.9,23.9,11.8,12.95,axis='u',over=0.35)  # slightly gabled membrane roof
    seg_walls(s, -38.5, -26.8, -23.9, 23.9, 0, 7.0)
    s.box(-38.75,-26.55,-24.15,24.15,7.0,7.6,'roof')
    # === stage 2: openings/features ===
    for t in [0.083, 0.25, 0.417, 0.583, 0.75, 0.917]: s.win(((U0,V1),(U1,V1)),t,1.0,2.0,3.7,'rect')
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((U1,V0),(U0,V0)),t,1.0,2.0,3.7,'rect')
    for t in [0.25, 0.75]: s.win(((U1,V0),(U1,V1)),t,1.0,2.0,3.7,'rect')
    for t in [0.25, 0.75]: s.win(((U0,V1),(U0,V0)),t,1.0,2.0,3.7,'rect')
    for t in [0.083, 0.25, 0.417, 0.583, 0.75, 0.917]: s.win(((U0,V1),(U1,V1)),t,1.0,6.0,7.7,'rect')
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((U1,V0),(U0,V0)),t,1.0,6.0,7.7,'rect')
    for t in [0.25, 0.75]: s.win(((U1,V0),(U1,V1)),t,1.0,6.0,7.7,'rect')
    for t in [0.25, 0.75]: s.win(((U0,V1),(U0,V0)),t,1.0,6.0,7.7,'rect')
    # === stage 3: materials/refinement ===
    [s.box(u-4.6,u+4.6,V1-0.06,V1+0.18,0.2,10.8,'accent') for u in (-19.5,-6.5,6.5,19.5)]; [s.box(u-0.12,u+0.12,V1+0.18,V1+0.30,0.2,10.8,'trim') for u in (-13,0,13)]; [s.win(((-38.5,23.9),(-26.8,23.9)),t,1.1,1.4,3.1) for t in (0.25,0.5,0.75)]; [s.win(((-38.5,23.9),(-26.8,23.9)),t,1.1,4.6,6.3) for t in (0.25,0.5,0.75)]
    # === stage 5: judge fix (97ac642f) ===
    # folding-door leaf seams + tracks at full height on the north face
    s.box(U0,U1,V1+0.16,V1+0.34,10.8,11.15,'trim')              # head track
    for u in (-24.1,-19.5,-14.9,-11.1,-6.5,-1.9,1.9,6.5,11.1,14.9,19.5,24.1):
        s.box(u-0.07,u+0.07,V1+0.18,V1+0.3,0.2,10.8,'trim')    # leaf seams
    for h in (2.85,5.5,8.15):
        s.box(U0+0.6,U1-0.6,V1+0.18,V1+0.3,h,h+0.14,'trim')    # horizontal leaf joints
    # grouped lean-to windows, both floors, west face
    for v in (-19,-11.5,-4,4,11.5,19):
        s.win(((-38.5,-23.9),(-38.5,23.9)),(v+23.9)/47.8,1.15,1.4,3.1)
        s.win(((-38.5,-23.9),(-38.5,23.9)),(v+23.9)/47.8,1.15,4.6,6.3)
    # galbestos panel seams on the long side walls
    for i in range(12):
        u=-24.2+i*4.4
        s.box(u-0.06,u+0.06,V0-0.12,V0-0.02,0,11.8,'trim')
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
