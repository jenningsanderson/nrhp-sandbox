#!/usr/bin/env python3
"""F. E. Company Machine Shop, Fairbanks (95001164). Evidence: Galvanized corrugated metal over shiplap; metal/asphalt roof; north third roof ~16ft, remainder ~20ft; additions: auto shop east 48ft, electrical west 32ft, open storage north 64ft of south elevation
Match: point-in-footprint 2259.1m2/57.5x46.4m h~7.8; machine shop + additions modeled inside oversized industrial footprint. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "95001164"; NAME = 'F. E. Company Machine Shop'
GERS = "d13563b7-6ced-488c-9250-b4cbf8a8ca1e"
ANG = 177.7; EAVE = 6.1; TOTAL = 7.4
WALL = [0.6, 0.61, 0.6, 1]; ROOF = [0.48, 0.48, 0.47, 1]; ACCENT = [0.24, 0.26, 0.28, 1]; TEXTURE = "metal"
ANCHOR = (-147.7197515625, 64.8534190375)
WKB = "01030000000100000009000000aa65c636047762c07e39b35da1365040fc6772d60c7762c0483dfa15a13650400b804cc60c7762c0914eb8b29f36504077a96cb30c7762c0f761180b9e36504032ace28d0c7762c093043cc49a3650404cedfb26037762c0a59d3f129b365040ae484c50037762c038f2e5aa9e3650405d555117047762c091f52fa49e365040aa65c636047762c07e39b35da1365040"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'd13563b7-6ced-488c-9250-b4cbf8a8ca1e', 'version': 2, 'outline': [[-147.7192644, 64.853599], [-147.7203171, 64.8535819], [-147.7203094, 64.8534972], [-147.7203004, 64.8533962], [-147.7202825, 64.8531962], [-147.7191348, 64.8532148], [-147.7191545, 64.8534343], [-147.7192494, 64.8534327], [-147.7192644, 64.853599]]},
]
U0, U1, V0, V1 = -24, 24, -13, 1  # main block, footprint UV metres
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
    seg_walls(s, -24, 24, -13, 1, 0, 6.1)
    s.roof_gable(-24,24,-13,1,6.1,7.05,axis='u',over=0.3)  # stage5: clean main roof ~20ft
    seg_walls(s, -24, 24, 1, 13, 0, 4.9)
    s.roof_shed_v(-24,24,1,13,4.95,4.45,over=0.25)  # stage5: north third ~16ft, stepped below main, no overlap
    s.box(-24,24,0.85,1.15,4.9,6.1,'wall')  # stage5: step wall between heights
    # === stage 2: openings/features ===
    for t in [0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95]: s.win(((U0,V1),(U1,V1)),t,1.0,2.2,3.9000000000000004,'rect')
    for t in [0.05, 0.15, 0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.85, 0.95]: s.win(((U1,V0),(U0,V0)),t,1.0,2.2,3.9000000000000004,'rect')
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((U1,V0),(U1,V1)),t,1.0,2.2,3.9000000000000004,'rect')
    for t in [0.125, 0.375, 0.625, 0.875]: s.win(((U0,V1),(U0,V0)),t,1.0,2.2,3.9000000000000004,'rect')
    # === stage 3: materials/refinement ===
    [s.box(u-2.4,u+2.4,-13.35,-12.95,0,4.4,'accent') for u in (-16,0,16)]; [s.box(u-2.4,u+2.4,-13.42,-13.34,h,h+0.1,'trim') for u in (-16,0,16) for h in (1.1,2.2,3.3)]; [s.win(((-24,13),(24,13)),t,2.2,2.8,4.4,'rect') for t in (0.15,0.35,0.55,0.75,0.9)]; s.cyl(18,-6,0.35,7.0,9.0,mat='trim',seg=10)

    # stage 5: documented additions as legible volumes -- auto shop
    # east, electrical west, open storage north (posts + roof);
    # big shop doors on north elevation too. Placement provisional.
    seg_walls(s,24,31,-9,1,0,4.6)
    s.roof_shed_u(24,31,-9,1,4.6,4.1,over=0.25)
    s.box(30.8,31.2,-6.2,-1.8,0.1,3.9,'accent')
    seg_walls(s,-30,-24,-8,0,0,3.8)
    s.roof_shed_u(-30,-24,-8,0,3.8,4.3,over=0.25)
    s.win(((-30,-8),(-24,-8)),0.5,1.2,0.1,2.6,'door')
    [s.column(u,16.6,0,3.4,r=0.12) for u in (-18,-9,0,9,18)]
    s.roof_shed_v(-20,20,13,17,3.85,3.4,over=0.3)
    [s.box(u-2.2,u+2.2,12.95,13.35,0,3.9,'accent') for u in (-14,2,16)]
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height 7.827478885650635.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 fix applied; pending independent re-judge"}))
