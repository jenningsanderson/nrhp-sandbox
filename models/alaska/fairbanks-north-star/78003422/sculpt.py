#!/usr/bin/env python3
"""Federal Building, Fairbanks (78003422). Evidence: Rectangular 128x92ft concrete, three full floors + small 4th/5th penthouse areas; paired double-hung windows per bay; projecting one-story vestibule with three doors; pilaster/spandrel ornament Photos: flat-roofed 3-story block, regular paired windows, central projecting entry
Match: point-in-footprint 1179.9m2/40.8x30.8m h~12.3; documented rectangular 128x92ft (39x28m) concrete federal building fits footprint. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "78003422"; NAME = 'Federal Building'
GERS = "78aec87c-6055-4dc0-9fe3-d1e327454e91"
ANG = 103.2; EAVE = 12.0; TOTAL = 14.6
WALL = [0.82, 0.8, 0.75, 1]; ROOF = [0.45, 0.45, 0.44, 1]; ACCENT = [0.2, 0.22, 0.25, 1]; TEXTURE = "concrete"
ANCHOR = (-147.7215343, 64.84296655)
WKB = "010300000001000000050000001c3746fc147762c02326f26ef635504028c7aefe197762c0354f649cf53550408b3f40ad187762c0a964a5eeef355040cc7a3194137762c03705e8adf03550401c3746fc147762c02326f26ef6355040"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': '78aec87c-6055-4dc0-9fe3-d1e327454e91', 'version': 2, 'outline': [[-147.7213117, 64.8431661], [-147.7219232, 64.8431159], [-147.7217623, 64.8427693], [-147.72114, 64.8428149], [-147.7213117, 64.8431661]]},
]
U0, U1, V0, V1 = -19.5, 19.5, -14, 14  # main block, footprint UV metres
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
    seg_walls(s, -19.5, 19.5, -14, 14, 0, 12.0)
    s.box(-19.75,19.75,-14.25,14.25,12.0,12.5,'roof')
    # === stage 2: openings/features ===
    for t in [0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95]: s.win(((U0,V1),(U1,V1)),t,1.0,2.2,3.9000000000000004,'rect')
    for t in [0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95]: s.win(((U1,V0),(U0,V0)),t,1.0,2.2,3.9000000000000004,'rect')
    for t in [0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929]: s.win(((U1,V0),(U1,V1)),t,1.0,2.2,3.9000000000000004,'rect')
    for t in [0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929]: s.win(((U0,V1),(U0,V0)),t,1.0,2.2,3.9000000000000004,'rect')
    for t in [0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95]: s.win(((U0,V1),(U1,V1)),t,1.0,6.0,7.7,'rect')
    for t in [0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95]: s.win(((U1,V0),(U0,V0)),t,1.0,6.0,7.7,'rect')
    for t in [0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929]: s.win(((U1,V0),(U1,V1)),t,1.0,6.0,7.7,'rect')
    for t in [0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929]: s.win(((U0,V1),(U0,V0)),t,1.0,6.0,7.7,'rect')
    for t in [0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95]: s.win(((U0,V1),(U1,V1)),t,1.0,9.8,11.5,'rect')
    for t in [0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95]: s.win(((U1,V0),(U0,V0)),t,1.0,9.8,11.5,'rect')
    for t in [0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929]: s.win(((U1,V0),(U1,V1)),t,1.0,9.8,11.5,'rect')
    for t in [0.071, 0.214, 0.357, 0.5, 0.643, 0.786, 0.929]: s.win(((U0,V1),(U0,V0)),t,1.0,9.8,11.5,'rect')
    # === stage 3: materials/refinement ===
    s.box(-6,6,14,16.2,0,4.4,'wall'); s.box(-6.4,6.4,13.8,16.6,4.4,4.8,'roof'); [s.win(((-6,16.2),(6,16.2)),t,1.3,0.1,3.2,'door') for t in (0.25,0.5,0.75)]; s.box(-7,7,-6,6,12.5,14.6,'wall'); s.box(-7.4,7.4,-6.4,6.4,14.6,14.95,'roof'); s.band(-19.5,19.5,-14,14,11.3,12.0,mat='trim',off=0.09)
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height 12.279391288757324.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
