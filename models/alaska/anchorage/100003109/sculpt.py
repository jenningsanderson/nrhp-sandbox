#!/usr/bin/env python3
"""Greater Friendship Baptist Church, Anchorage (100003109). Evidence: 1-story over raised basement concrete-block church, gable asphalt roof, small belfry and spire at south roof end, six bays with buttresses east/west Three sets of tall paired yellow-glass casements, arctic entries on east with grey lap siding and false fronts, south facade cross and inscribed slab, no south windows Photos placeholder; form from Section 7 description
Match: point-in named Greater Friendship Baptist Church footprint 418m2/22.9x18.1m vs documented 40.2x75ft (280m2): footprint too-big, documented church modeled inside. Origin = footprint anchor."""
import math, sys
from pathlib import Path

REF = "100003109"; NAME = 'Greater Friendship Baptist Church'
GERS = "0e6d59fb-f80c-4b70-a764-3d897d742a62"
ANG = 90.6; EAVE = 5.4; TOTAL = 12.2
WALL = [0.8, 0.78, 0.72, 1]; ROOF = [0.32, 0.31, 0.3, 1]; ACCENT = [0.85, 0.7, 0.3, 1]; TEXTURE = "stucco"
ANCHOR = (-149.86641559999998, 61.2098842)
WKB = "01030000000100000005000000bf65a950b8bb62c034c40ce8e09a4e4062d5c512bbbb62c0e6caa0dae09a4e40e249c109bbbb62c0432e8210da9a4e403fdaa447b8bb62c09027ee1dda9a4e40bf65a950b8bb62c034c40ce8e09a4e40"
# Overture footprints the model is built on; county index.yaml lists the same versions.
FOOTPRINTS=[{'gersId': '0e6d59fb-f80c-4b70-a764-3d897d742a62', 'version': 3, 'outline': [[-149.8662494, 61.2099886], [-149.8665861, 61.209987], [-149.8665818, 61.2097798], [-149.8662451, 61.2097814], [-149.8662494, 61.2099886]]}]
U0, U1, V0, V1 = -11.2, 11.2, -6.1, 6.1  # main block, footprint UV metres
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
    seg_walls(s, -11.2, 11.2, -6.1, 6.1, 0, 5.4)
    s.roof_gable(-11.2,11.2,-6.1,6.1,5.4,8.4,axis='u',over=0.35)
    # === stage 2: openings/features ===
    for t in [0.083, 0.25, 0.417, 0.583, 0.75, 0.917]: s.win(((U0,V1),(U1,V1)),t,1.0,1.8,3.8,'gothic')
    for t in [0.083, 0.25, 0.417, 0.583, 0.75, 0.917]: s.win(((U1,V0),(U0,V0)),t,1.0,1.8,3.8,'gothic')
    for t in [0.5]: s.win(((U1,V0),(U1,V1)),t,1.0,1.8,3.8,'gothic')
    for t in [0.5]: s.win(((U0,V1),(U0,V0)),t,1.0,1.8,3.8,'gothic')
    # === stage 3: materials/refinement ===
    s.cyl(-9.5,0,0.85,7.6,9.2,mat='wall',seg=8); s.cone(-9.5,0,1.1,9.2,11.6,mat='roof',seg=8); s.box(-9.57,-9.43,-0.07,0.07,11.6,12.5,'trim'); s.box(-9.72,-9.28,-0.05,0.05,12.05,12.18,'trim'); [s.box(u-0.35,u+0.35,V1,V1+0.55,0,5.4,'wall') for u in (-9,-5.4,-1.8,1.8,5.4,9)]; [s.box(u-0.35,u+0.35,V0-0.55,V0,0,5.4,'wall') for u in (-9,-5.4,-1.8,1.8,5.4,9)]; pass  # arctic entries rebuilt stage 5; s.box(U0-0.16,U0+0.02,-0.12,0.12,3.2,6.4,'trim'); s.box(U0-0.16,U0+0.02,-0.85,0.85,5.0,5.28,'trim'); s.win(((U0,V1),(U0,V0)),0.5,1.5,0.15,2.8,'door')
    # === stage 5: judge fix (97ac642f) ===
    # raised basement storey: concrete band + regular basement windows + steps
    s.band(U0,U1,V0,V1,0,1.35,mat='trim',off=0.1)
    for t in (0.14,0.3,0.46,0.62,0.78,0.92):
        s.win(((U0,V1),(U1,V1)),t,0.8,0.45,1.15); s.win(((U1,V0),(U0,V0)),t,0.8,0.45,1.15)
    s.steps(((U0,V1),(U0,V0)),0.5,w=2.2,top=1.0,n=4)
    # inscribed slab (unlettered) on the south facade beside the door
    s.box(U0-0.2,U0-0.05,1.5,3.7,1.7,3.15,'trim')
    for h in (2.0,2.35,2.7):
        s.box(U0-0.28,U0-0.2,1.75,3.45,h,h+0.1,'accent')
    # grey lap-sided arctic-entry false fronts: slanted top, gable behind, paired doors
    for (a,b) in ((-5.2,-2.0),(2.0,5.2)):
        seg_walls(s,a,b,V1,V1+1.6,0,3.1)
        s.roof_gable(a,b,V1-0.2,V1+1.6,3.1,4.15,axis='v',over=0.18)
        for k in range(4):  # diagonally slanted false-front top, stepped
            s.box(a,b,V1+1.55,V1+1.72,3.1+k*0.26,3.36+k*0.26,'wall')
        s.win(((a,V1+1.6),(b,V1+1.6)),0.5,1.5,0.15,2.75,'door')
        for h in (0.8,1.5,2.2):  # lap siding lines
            s.box(a,b,V1+1.6,V1+1.68,h,h+0.09,'trim')
    s.band(U0, U1, V0, V1, 0, 0.55, mat="accent", off=0.05)
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 'Eave {EAVE}m, total {TOTAL}m per nomination stories/photo and Overture height 5.906348705291748.')

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      stage=5, texture_from_stage=5, wall_color_from_stage=5,
                      extras={"held": True,
                              "heldReason": "awaiting independent judge"}))
