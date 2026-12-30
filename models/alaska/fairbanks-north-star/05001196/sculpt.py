#!/usr/bin/env python3
"""Constitution Hall, Fairbanks (05001196). Evidence: Two-story reinforced concrete, asymmetrical; full basement; L-shaped single-story wrap on south/southwest; one-story rear extension; vestibule in southern wing Photos: flat roof, regular window bays with vertical fins on long facade, large stair window at one end, low entrance wing
Match: point-in Wood Center 5992m2 rejected; named Constitution Hall candidate 1, 862.7m2/47.6x35.8m h~12.7 at 39.2m chosen by name; documented two-story concrete hall + L-shaped single-story wrap modeled inside. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "05001196"; NAME = 'Constitution Hall'
GERS = "ce7d1c24-85cf-4f01-86a0-0f6df79f96fa"
ANG = 77.5; EAVE = 9.0; TOTAL = 9.4
WALL = [0.82, 0.8, 0.75, 1]; ROOF = [0.45, 0.45, 0.44, 1]; ACCENT = [0.2, 0.22, 0.25, 1]; TEXTURE = "concrete"
ANCHOR = (-147.82206690625, 64.8573741875)
WKB = "01030000000100000011000000108013654a7a62c09359187de03650403e71a5434c7a62c0fe7c00f7e136504023f02ce64c7a62c0d45c1377e1365040826b932f4d7a62c0b6b9313de13650406f568eda4e7a62c0c2a6cea3e236504045ffba89507a62c028165344e13650409ed4f25e507a62c0bca71721e13650409ff133e44e7a62c0764309e9df365040e0ac776e507a62c0b84fd88fde365040259694bb4f7a62c0659934fcdd3650404e9cdcef507a62c030a017eedc36504069adc32c4f7a62c0a2197a7adb365040ac8b80af4d7a62c006f357c8dc365040fc36c4784d7a62c02a9b28f8dc365040fc08b2544d7a62c047270120dd3650402c2e8eca4d7a62c0650ffe8fdd365040108013654a7a62c09359187de0365040"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'ce7d1c24-85cf-4f01-86a0-0f6df79f96fa', 'version': 3, 'outline': [[-147.8215814, 64.8574517], [-147.8218096, 64.8575418], [-147.8218871, 64.8575113], [-147.8219221, 64.8574975], [-147.8221257, 64.857583], [-147.8223313, 64.8574992], [-147.8223109, 64.8574908], [-147.8221303, 64.8574164], [-147.8223183, 64.8573341], [-147.822233, 64.8572989], [-147.82238, 64.8572345], [-147.8221649, 64.8571459], [-147.8219831, 64.8572255], [-147.821957, 64.8572369], [-147.8219398, 64.8572464], [-147.821996, 64.8572731], [-147.8215814, 64.8574517]]},
]
U0, U1, V0, V1 = -17, 13, -7, 7  # main block, footprint UV metres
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
    seg_walls(s, -17, 13, -7, 7, 0, 9.0)
    s.box(-17.25,13.25,-7.25,7.25,9.0,9.4,'roof')
    seg_walls(s, -17, 5, 7, 12, 0, 4.2)
    s.box(-17.25,5.25,6.75,12.25,4.2,4.6,'roof')
    seg_walls(s, -21, -17, -7, 12, 0, 4.2)
    s.box(-21.25,-16.75,-7.25,12.25,4.2,4.6,'roof')
    # === stage 2: openings/features ===
    for t in [0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944]: s.win(((U0,V1),(U1,V1)),t,1.0,2.0,3.7,'rect')
    for t in [0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944]: s.win(((U1,V0),(U0,V0)),t,1.0,2.0,3.7,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U1,V1)),t,1.0,2.0,3.7,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U0,V1),(U0,V0)),t,1.0,2.0,3.7,'rect')
    for t in [0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944]: s.win(((U0,V1),(U1,V1)),t,1.0,6.0,7.7,'rect')
    for t in [0.056, 0.167, 0.278, 0.389, 0.5, 0.611, 0.722, 0.833, 0.944]: s.win(((U1,V0),(U0,V0)),t,1.0,6.0,7.7,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U1,V0),(U1,V1)),t,1.0,6.0,7.7,'rect')
    for t in [0.167, 0.5, 0.833]: s.win(((U0,V1),(U0,V0)),t,1.0,6.0,7.7,'rect')
    # === stage 3: materials/refinement ===
    [s.box(u-0.22,u+0.22,6.85,7.45,0,9.0,'trim') for u in range(-15,14,3)]; [s.box(u-0.22,u+0.22,-7.45,-6.85,0,9.0,'trim') for u in range(-15,14,3)]; s.box(12.85,13.5,-2.1,2.1,0.9,8.1,'accent'); [s.box(13.48,13.56,v-0.07,v+0.07,0.9,8.1,'trim') for v in (-1.4,0,1.4)]; [s.box(13.48,13.56,-2.1,2.1,h,h+0.12,'trim') for h in (2.7,4.5,6.3)]; s.box(-13,-7,12,14.2,0,3.4,'wall'); s.box(-13.3,-6.7,11.8,14.5,3.4,3.7,'roof'); s.win(((-13,14.2),(-7,14.2)),0.5,2.4,0.1,2.8,'door')

    # stage 5: fin rhythm carried around ends; entry canopy at vestibule
    [s.box(12.85,13.4,v-0.22,v+0.22,0,9.0,'trim') for v in (-6,-3.6,3.6,6)]
    s.box(-11.2,-8.8,14.2,15.6,3.0,3.25,'trim')
    [s.column(u,15.4,0,3.0,r=0.09) for u in (-11.0,-9.0)]
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height 12.742064476013184.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 fix applied; pending independent re-judge"}))
