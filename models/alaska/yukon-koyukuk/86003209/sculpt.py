#!/usr/bin/env python3
"""Upper East Fork Cabin No. 29, Denali National Park & Preserve (86003209). Evidence: Patrol cabin (1929, Alaska Road Commission/NPS); site: storage shed near north wall, outhouse upslope east, recent small log cabin 100ft away; Murie wolf-study base 1940-41 Section 7 description thin in digest; form modeled as Denali patrol-cabin type: log, gable roof, porch (flagged)
Match: named East Fork Patrol Cabin 47.4m2/7.7x6.1m at 5.2m; patrol cabin + storage shed trace, footprint too-big for cabin alone. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "86003209"; NAME = 'Upper East Fork Cabin No. 29'
GERS = "f433224b-36e8-4891-960d-7a0f4a91c173"
ANG = 1.3; EAVE = 2.6; TOTAL = 4.1
WALL = [0.45, 0.36, 0.26, 1]; ROOF = [0.38, 0.34, 0.3, 1]; ACCENT = [0.16, 0.13, 0.1, 1]; TEXTURE = "log"
ANCHOR = (-149.78052865, 63.5578543)
WKB = "01030000000100000005000000c48fd6bdfab862c012482ea468c74f40b252f7b7fab862c0782d7cd866c74f400fc69970f9b862c0c526e8e566c74f4021037976f9b862c05f419ab168c74f40c48fd6bdfab862c012482ea468c74f40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[
 {'gersId': 'f433224b-36e8-4891-960d-7a0f4a91c173', 'version': 1, 'outline': [[-149.7806081, 63.5578809], [-149.7806053, 63.5578261], [-149.7804492, 63.5578277], [-149.780452, 63.5578825], [-149.7806081, 63.5578809]]},
]
U0, U1, V0, V1 = -3.0, 2.2, -2.2, 2.2  # main block, footprint UV metres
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
    seg_walls(s, -3.0, 2.2, -2.2, 2.2, 0, 2.6)
    s.roof_gable(-3.0,2.2,-2.2,2.2,2.6,4.1,axis='u',over=0.35)
    # === stage 2: openings/features ===
    for t in [0.25, 0.75]: s.win(((U0,V1),(U1,V1)),t,1.0,1.1,2.8,'rect')
    for t in [0.5]: s.win(((U1,V0),(U0,V0)),t,1.0,1.1,2.8,'rect')
    for t in [0.5]: s.win(((U1,V0),(U1,V1)),t,1.0,1.1,2.8,'rect')
    for t in [0.5]: s.win(((U0,V1),(U0,V0)),t,1.0,1.1,2.8,'rect')
    # === stage 3: materials/refinement ===
    s.box(-3.0,2.2,2.2,3.6,0,0.16,'trim'); [s.column(u,3.45,0,2.4,r=0.11) for u in (-2.8,2.0)]; s.roof_shed_v(-3.0,2.2,2.2,3.6,2.62,2.32,over=0.3); s.win(((-3.0,2.2),(2.2,2.2)),0.5,0.95,0.1,2.1,'door'); seg_walls(s,2.55,3.45,-2.95,-2.0,0,1.65,mat='wall'); s.roof_shed_u(2.55,3.45,-2.95,-2.0,1.85,1.65,over=0.2); s.win(((2.55,-2.0),(3.45,-2.0)),0.5,0.75,0.05,1.45,'door')  # stage5: small log storage shed with door

    # stage 5: log courses so shed/cabin read as log, porch rail
    [s.band(U0,U1,V0,V1,h,h+0.07,mat='accent',off=0.04) for h in (0.7,1.35,2.0)]
    s.rail(((-3.0,3.5),(2.2,3.5)),0.2,0.95,n=8)
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height None.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "stage-5 fix applied; pending independent re-judge"}))
